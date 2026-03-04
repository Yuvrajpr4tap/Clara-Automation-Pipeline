import json

def show_diff(v1_path,v2_path):

    v1 = json.load(open(v1_path))
    v2 = json.load(open(v2_path))

    print("\n🔍 FIELD CHANGES\n")

    for k in v2:

        if v1.get(k) != v2.get(k):

            print(k)
            print("v1:",v1.get(k))
            print("v2:",v2.get(k))
            print()