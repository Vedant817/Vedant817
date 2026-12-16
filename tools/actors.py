"""Hand-drawn character tiles with transparent backgrounds."""

from pathlib import Path

from PIL import Image

palette = {
    "k": "26233c",
    "w": "fff8dd",
    "p": "ff9092",
    "b": "b6bed5",
    "r": "e64445",
    "y": "ffcf47",
    "a": "ed823e",
    "g": "57b875",
    "c": "74dfda",
    "v": "9475e2",
}
tiles = {
    "pip": [
        "...kk.....kk...",
        "..kwwk...kwwk..",
        "..kpwk...kwpk..",
        "..kpwk...kwpk..",
        "..kbwwkkkwwbk..",
        "..kwwwwwwwwwk..",
        ".kwwwwwwwwwwwk.",
        ".kwwkwwwwwkwwk.",
        ".kwpkwwkwwkpwk.",
        ".kbwwwkkkwwwbk.",
        "..kkbbbbbbbkk..",
        "...krrryrrrkkk.",
        "..kwwwwwwwwkrk.",
        "..kbwwwwwwbkk..",
        "...kkbbbbbkk...",
        "..kwwkkkkkwwk..",
        "..kkk.....kkk..",
    ],
    "sprig": [
        "..kk...kk..",
        "..kgk.kgk..",
        "...kgkgk...",
        "...kkkkk...",
        ".kkgggggkk.",
        "kgcccccccgk",
        "kgckccckcgk",
        "kgppcccppgk",
        ".kgggggggk.",
        "..kkk.kkk..",
    ],
    "ember": [
        "....kk.....",
        "...kyk..k..",
        "..kyyk.kak.",
        ".kyyaykaak.",
        ".kyaaaaak..",
        "kaaaaaaaaak",
        "kawkwwwkwak",
        "kawwwwwwwak",
        ".kaaaaaaak.",
        "..kkk.kkk..",
    ],
    "plum": [
        "kk.......kk",
        "kvkk...kkvk",
        "kvcvkkkvcvk",
        ".kvvvvvvvk.",
        "kvvvvvvvvvk",
        "kvwkwwwkwvk",
        "kvppwwwppvk",
        ".kvvvyvvvk.",
        "..kkkkkkk..",
        "..kk...kk..",
    ],
    "nova": [
        ".....k.....",
        "....kyk....",
        "....kyk....",
        "kkkkkykkkkk",
        "kyyyyyyyyyk",
        ".kywkwkwyk.",
        "..kyyyyyk..",
        "..kyyykyk..",
        ".kyyk.kkyk.",
        "kkk.....kkk",
    ],
    "train": [
        "....kkkk..........kkkkkkkkkkkkk..",
        "....krrk..........krrrrrrrrrrrk..",
        "....krrk...........kkkkkkkkkkk...",
        "....krrk...........kccckkccclk...".replace("l", "c"),
        "...kkkkkkkkkkkkkkkkkccckkcccck...",
        "..krrrrrrrrrrrrrrrrkccckkcccck...",
        "..kyyyyyyyyyyyyyyyyrkkkkkkkkkk...",
        "..krrrrrrrrrrrrrrrrrrrrrrrrrrk...",
        ".kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk.",
        "kkk..kkk..kkk...kkkk...kkkk......",
        "....kyyykkyyyk.kyyyyk.kyyyyk.....",
        ".....kkk..kkk...kkkk...kkkk......",
    ],
}
for name, rows in tiles.items():
    im = Image.new("RGBA", (max(map(len, rows)), len(rows)))
    for y, row in enumerate(rows):
        for x, char in enumerate(row):
            if char != ".":
                im.putpixel((x, y), tuple(bytes.fromhex(palette[char])))
    im.save(Path("site") / (name + ".png"))
