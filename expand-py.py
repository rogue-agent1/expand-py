#!/usr/bin/env python3
"""Convert tabs to spaces and vice versa."""
import sys,argparse
def main():
    p=argparse.ArgumentParser();p.add_argument("file",nargs="?");p.add_argument("-t","--tabsize",type=int,default=4)
    p.add_argument("-u","--unexpand",action="store_true")
    a=p.parse_args();text=(open(a.file) if a.file else sys.stdin).read()
    if a.unexpand: print(text.replace(" "*a.tabsize,"\t"),end="")
    else: print(text.expandtabs(a.tabsize),end="")
if __name__=="__main__": main()
