def merge_dict(old, new):

    for k,v in new.items():

        if v not in [None,"",[]]:

            old[k] = v

    return old