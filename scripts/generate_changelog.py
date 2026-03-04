def generate_changelog(v1,v2):

    changes = []

    for k in v2:

        if v1.get(k) != v2.get(k):

            changes.append(
                f"{k}: {v1.get(k)} -> {v2.get(k)}"
            )

    return "\n".join(changes)