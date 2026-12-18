# Third-party notices

The LNGVTY Editor's own code is under the license in [LICENSE](LICENSE). It installs and uses the open source tools below, which keep their own licenses. None of them is changed by the LNGVTY Editor, and none of their authors endorses it.

| Tool | What it does here | License | Source |
|---|---|---|---|
| HyperFrames 0.10.43 (HeyGen) | The renderer that turns each project into an MP4, and the design check | Apache License 2.0 | https://github.com/heygen-com/hyperframes |
| GSAP 3.15.0 | Animation timing inside the renderer | GSAP Standard "No Charge" License | https://gsap.com/standard-license |
| ffmpeg (installed with Homebrew) | Cutting, grading and encoding video | LGPL 2.1+ / GPL 2+ | https://ffmpeg.org |
| OpenAI Whisper | Word-by-word transcripts and captions | MIT | https://github.com/openai/whisper |
| PyTorch, torchaudio | Runs Whisper and the voice cleaner | BSD-3-Clause | https://github.com/pytorch/pytorch |
| DeepFilterNet | Voice clean-up | MIT / Apache 2.0 | https://github.com/Rikorose/DeepFilterNet |
| OpenCV, NumPy, Pillow | Image processing for cutouts | Apache 2.0, BSD-3-Clause, MIT-CMU | https://opencv.org, https://numpy.org, https://python-pillow.org |
| Playfair Display | The big serif words | SIL Open Font License 1.1 (see `licenses/OFL-PlayfairDisplay.txt`) | https://github.com/clauseggers/Playfair-Display |

Times New Roman, SF and New York are Apple's system fonts. The installer copies them from your own Mac and they are not included in this repository.

The renderer is installed from npm as the package `hyperframes`, and each project folder keeps a `hyperframes.json` settings file because the renderer reads its settings from that file name. A copy of the Apache 2.0 license is in `licenses/APACHE-2.0.txt`.
