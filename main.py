"""Entry for make.fun bounty."""
import os
TEXT="Emotionally available, but only between the expired yogurt and the third jar of mustard he swears he'll finish."
def main():
 out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(out,exist_ok=True)
 open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT+"\n")
 print(TEXT)
if __name__=="__main__":main()
