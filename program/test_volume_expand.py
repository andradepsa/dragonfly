"""Teste controlado fora de producao: API falsa, nenhum repo real."""
import copy, json, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import volume_expand as ve

CONFIG = {
    "owner": "andradepsa", "projects_per_discipline": 1,
    "volume_limit_bytes": 1_000_000_000,
    "central_folder": {"repository": "dragonfly", "volumes": ["dragonfly"]},
    "projects": [
        {"discipline": "mathematics", "name": "Mathematics", "code": "mat",
         "volume": 1, "repository": "dragonfly-mathematics",
         "site_base": "https://andradepsa.github.io/dragonfly-mathematics"},
        {"discipline": "physics", "name": "Physics", "code": "phy",
         "volume": 1, "repository": "dragonfly-physics",
         "site_base": "https://andradepsa.github.io/dragonfly-physics"},
    ],
}


class FakeGitHub(ve.GitHub):
    def __init__(self, token="fake"):
        super().__init__(token)
        self.created, self.files, self.pages = [], {}, []

    def repo_size_bytes(self, owner, repo):
        return 0

    def create_repo(self, name, description):
        self.created.append(name)
        return True

    def put_file(self, owner, repo, path, text, message):
        self.files[(repo, path)] = text
        return 201

    def get_raw(self, owner, repo, path):
        if path == "config.json":
            return json.dumps({"discipline_code": "mat"})
        return "name: publish\n"

    def enable_pages(self, owner, repo):
        self.pages.append(repo)


class TestExpand(unittest.TestCase):
    def test_cria_volume2_disciplina_e_central_mantendo_antigos(self):
        gh = FakeGitHub()
        config, actions = ve.expand(
            copy.deepcopy(CONFIG), gh,
            simulate={"dragonfly-mathematics": 1_200_000_000,
                      "dragonfly-physics": 10,
                      "dragonfly": 1_000_000_000},  # exatamente 1 GB
            log=lambda *a: None)
        self.assertEqual(gh.created,
                         ["dragonfly-mathematics-2", "dragonfly-2"])
        repos = [p["repository"] for p in config["projects"]]
        self.assertIn("dragonfly-mathematics", repos)      # antigo fica
        self.assertIn("dragonfly-mathematics-2", repos)    # novo entra
        self.assertEqual(config["projects_per_discipline"],
                         {"mathematics": 2, "physics": 1})
        self.assertEqual(config["central_folder"]["volumes"],
                         ["dragonfly", "dragonfly-2"])
        seeded = gh.files[("dragonfly-mathematics-2", "config.json")]
        self.assertIn('"discipline_code": "mat2"', seeded)
        self.assertIn(("dragonfly-mathematics-2",
                       ".github/workflows/publish-articles.yml"), gh.files)
        self.assertEqual([a["created"] for a in actions], [True, True])

    def test_abaixo_do_limite_nao_cria(self):
        gh = FakeGitHub()
        _, actions = ve.expand(copy.deepcopy(CONFIG), gh,
                               simulate={"dragonfly-mathematics": 999_999_999,
                                         "dragonfly-physics": 0,
                                         "dragonfly": 0},
                               log=lambda *a: None)
        self.assertEqual(gh.created, [])
        self.assertEqual(actions, [])

    def test_sem_token_avisa_e_nao_cria_nem_para(self):
        gh = FakeGitHub(token="")
        _, actions = ve.expand(
            copy.deepcopy(CONFIG), gh,
            simulate={"dragonfly-mathematics": 5_000_000_000,
                      "dragonfly-physics": 0, "dragonfly": 0},
            log=lambda *a: None)
        self.assertEqual(gh.created, [])
        self.assertEqual(actions[0]["to"], "dragonfly-mathematics-2")
        self.assertFalse(actions[0]["created"])

    def test_repete_volume3(self):
        config = copy.deepcopy(CONFIG)
        config["projects"].append(
            {"discipline": "mathematics", "name": "Mathematics",
             "code": "mat2", "volume": 2,
             "repository": "dragonfly-mathematics-2"})
        gh = FakeGitHub()
        config, _ = ve.expand(
            config, gh,
            simulate={"dragonfly-mathematics-2": 2_000_000_000,
                      "dragonfly-physics": 0, "dragonfly": 0},
            log=lambda *a: None)
        self.assertEqual(gh.created, ["dragonfly-mathematics-3"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
