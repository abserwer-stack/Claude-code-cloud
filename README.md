# LinkedIn headshot generator

A small Python CLI that turns a casual photo into a LinkedIn-style professional
headshot using OpenAI's `gpt-image-1` image-edits endpoint.

## Caveat

`gpt-image-1` produces photorealistic output but **does not guarantee exact
identity preservation** — the generated face will resemble the subject but may
not be a 1:1 match. Review carefully before posting. For the strongest identity
fidelity, consider a dedicated headshot service like Aragon AI, HeadshotPro, or
BetterPic.

## Install

```
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...   # or copy .env.example to .env
```

## Usage

```
python headshot.py --input peri.jpg --output peri-headshot.png
```

Results improve significantly if you pre-crop to just the subject. Open the
source in any image viewer, note the pixel bounding box around the person, and
pass it as `--crop-box x,y,w,h`:

```
python headshot.py \
  --input peri.jpg \
  --output peri-headshot.png \
  --crop-box 350,400,700,900
```

### Flags

| Flag          | Default         | Description                                          |
| ------------- | --------------- | ---------------------------------------------------- |
| `--input`     | *(required)*    | Source photo (any format Pillow can read).           |
| `--output`    | *(required)*    | Path for the generated PNG.                          |
| `--prompt`    | built-in        | Override the default headshot prompt.                |
| `--crop-box`  | *(none)*        | `x,y,w,h` pixel crop applied before sending.         |
| `--size`      | `1024x1024`     | Output size; also `1024x1536` or `1536x1024`.        |
