import re
OPS=["croix","étoile","égale","inter","union","rond","moins un","puissance","appartient à","fois entouré","plus entouré"]
def lent(t):
    for w in OPS:
        t=re.sub(r"(?<![,.:;!?])\s+"+w+r"\b(?!\s*[,.:;])", ", "+w+",", t)
    t=re.sub(r",\s*,", ",", t)
    return t
RATE="-12%"
