train_scenes = {"scene-A","scene-B"}
final_scenes = {"scene-C"}
assert train_scenes.isdisjoint(final_scenes)
ious = [1.,.1]
print(sum(ious)/len(ious),min(ious))
