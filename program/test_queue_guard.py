import queue_guard as q
assert q.check_similar("Heat Islands in Cities",[("Heat islands in cities","x"),("Ocean tides","y")])["blocked"]
assert not q.check_similar("Quantum Gardens of Mars",[("Ocean tides","y")])["blocked"]
k,r=q.dedupe([{"slug":"a"},{"slug":"a"},{"slug":"b"}]); assert len(k)==2 and r["removed_duplicates"]==["a"] and len(r["confirmation"])==2
rep=q.rejected(lambda u: {"rejected":[{"slug":"z","reason":"titulo semelhante"}],"approved":[1,2]})
assert rep["game"]["rejected"]==1 and rep["game"]["approved"]==2
assert q.sync_check(["Dragonfly-abc"],{"abc":{"url":"https://x"}})["all_synced"]
assert not q.sync_check(["Dragonfly-nope"],{})["all_synced"]
k,r=q.cleanup([{"status":"released"},{"status":"published"},{"status":"queued"}])
assert len(k)==1 and r["released"]==1 and r["published"]==1
print("7/7 ok")
