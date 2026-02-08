text=input("Enter a sentece: ")
text= text.split()
bwl=0
for wrd in text:
    wrdlen = len(wrd)
    if wrdlen>bwl:
        bwl=wrdlen
        print(bwl)
print("\nLargest Word: ")
for wrd in text:
    wrdlen = len(wrd)
    if wrdlen==bwl:
        print(wrd)