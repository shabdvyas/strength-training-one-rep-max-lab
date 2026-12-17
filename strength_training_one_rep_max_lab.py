"""One-rep max lab."""
def epley(w,r): return w*(1+r/30)
def brzycki(w,r): return w*36/(37-r) if r<37 else float("nan")
def lombardi(w,r): return w*(r**0.10)
def plate_load(target,bar=20):
    plates=[25,20,15,10,5,2.5,1.25]; side=(target-bar)/2; out=[]
    for p in plates:
        while side>=p-1e-9: out.append(p); side-=p
    return out,round(side,2)
def main():
    w,r=80,8
    ests=[epley(w,r),brzycki(w,r),lombardi(w,r)]
    print(f"Lift: {w}kg x {r} reps")
    for name,v in zip(["Epley","Brzycki","Lombardi"],ests): print(f"  {name:<9} 1RM ~ {v:.1f} kg")
    one_rm=sum(ests)/len(ests); print(f"  Average   1RM ~ {one_rm:.1f} kg\n")
    for pct in range(50,100,5):
        load=round(one_rm*pct/100/2.5)*2.5
        plates,left=plate_load(load)
        print(f"  {pct}% -> {load:>6} kg  plates/side {plates}")
    print("\nWarm-up: 40%x5, 60%x3, 75%x2, 85%x1, then work sets.")
if __name__=="__main__": main()
