"""Rebuild the review figure from saved reports and the declared synthetic image rule."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
edge=json.loads((ROOT/"21-computer-vision-cv/edge-evidence/report.json").read_text())
audio=json.loads((ROOT/"37-audio-and-speech-ml/asr-evidence/report.json").read_text())
fig, axes=plt.subplots(2,2,figsize=(10.5,8),layout="constrained")
for kind, ax in enumerate(axes[0]):
    rng=np.random.default_rng(2100+16*2+kind)
    pixels=np.full((4,4),20.,dtype=float)
    if kind==0: pixels[:,1:3]=220.
    else: pixels[1:3,:]=220.
    pixels=np.clip(np.round(pixels+rng.normal(0,8,pixels.shape)),0,255).astype(np.uint8)
    ax.imshow(pixels, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
    ax.set(title=["Vertical bar, class 0","Horizontal bar, class 1"][kind],xlabel="Column",ylabel="Row",xticks=range(4),yticks=range(4))
conditions = [("original", "Original"), ("half_gain", "Half gain"),
              ("noise_std300", "Noise"), ("resampled_8k_back16k", "Resampled")]
values = [audio["runs"][key]["wer"] for key, _ in conditions]
bars = axes[1, 0].bar([name for _, name in conditions], values,
                      color=["#126a91", "#126a91", "#9d470d", "#9d470d"], width=.62)
axes[1, 0].bar_label(bars, fmt="%.2f", padding=4, fontweight="bold")
axes[1, 0].set(title="One utterance, four conditions", ylabel="Word edits / 4 reference words", ylim=(0, .6))
bench = edge["benchmarks"]
cases = [("sklearn_single", "sklearn\n1 image"), ("onnx_single", "ONNX\n1 image"), ("onnx_batch", "ONNX\n8 images")]
bars = axes[1, 1].bar([label for _, label in cases], [bench[key]["median_ms"] for key, _ in cases],
                      color=["#754a88", "#14796a", "#14796a"], width=.62)
axes[1, 1].bar_label(bars, fmt="%.3f", padding=4, fontweight="bold")
axes[1, 1].margins(y=.18)
axes[1, 1].set(title="Warmed CPU inference", ylabel="Median time per call (ms)")
for ax in axes[1]:
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dbe4ed")
for ax in axes.flat:
    ax.title.set_fontweight("bold")
fig.savefig(Path(__file__).with_name("applications.png"), dpi=160)
plt.close(fig)
print("Saved applications.png")
