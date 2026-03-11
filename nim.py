stones=10
player=1

while stones>0:
    print("\n Remaining stones:",stones)
    move =int(input("player"+str(player)+",how many stones to remove:"))
    if move>=1 & move<=stones:
        stones=stones-move
    else:
        print("Invlid move.")
        continue
    if stones==0:
        print("player",player,"wins!")
        break
        if player==0:
            player=2
        else:
            player==1