def worth(rewards, patience):
    # rewards: the reward at each coming step, starting with right now
    # patience: what a reward one step later is worth, as a share of the same reward now (0 to 1)
    # return what the whole list is worth right now
    length = len(rewards)
    num = rewards[0]
    if length == 1:
        return num

    for i in range(length-1):
        num += rewards[i+1] * patience**(i+1) 
    return num
        


    