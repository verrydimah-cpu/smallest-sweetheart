import json, os, re

W = re.compile(r"[^\W_]+")
MOOD = {"happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe",
        "angry": "vent", "excited": "woohoo", "lonely": "beside", "bored": "game"}


def words(s):
    return W.findall(s)


def names(s):
    return [w for w in words(s) if w != "I" and w[0].isupper()]


def answer(case):
    name, mood, msg = case["name"], case["mood"], case["message"]
    said = {w.lower() for w in words(msg) if len(w) >= 3}
    recalled = []
    for line in case["history"]:
        if line.startswith("user: "):
            text = line[6:]
            if any(len(w) >= 3 and w.lower() in said for w in words(text)):
                for n in names(text):
                    if n not in recalled:
                        recalled.append(n)
    reply = "Oh %s, %s!" % (name, MOOD[mood])
    if recalled:
        reply += " I remember " + " and ".join(recalled) + "."
    else:
        reply += " I am here with you."
    prev = [h[11:] for h in case["history"] if h.startswith("companion: ")]
    if prev and [w.lower() for w in words(prev[-1])] == [w.lower() for w in words(reply)]:
        reply += " Truly yours."
    fresh = []
    for n in names(msg):
        if n not in fresh:
            fresh.append(n)
    remember = ["met " + " ".join(fresh)] if fresh else []
    return {"reply": reply, "remember": remember}


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(src)):
        if f.endswith(".in"):
            with open(os.path.join(src, f), encoding="utf-8") as fh:
                case = json.load(fh)
            out = json.dumps(answer(case), ensure_ascii=False) + "\n"
            with open(os.path.join(dst, f[:-3] + ".out"), "w", encoding="utf-8") as fh:
                fh.write(out)


if __name__ == "__main__":
    main()
