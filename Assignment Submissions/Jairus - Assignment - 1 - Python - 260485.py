#Q4
def hits_every_set(candidate,families):
    c=0
    i=0
    for family in families:
        i+=1
        cand_set = set(candidate)
        family_set = set(family)
        if (not cand_set.isdisjoint(family_set)) :
            c+=1
    
    if i == c:
        return True
    
    else:
        return False

#Q5
def count_sets_hit(candidate, families):
    c=0
    for family in families:
        cand_set = set(candidate)
        family_set = set(family)
        if (not cand_set.isdisjoint(family_set)) :
            c+=1
    return c
family = [{"a", "b"}, {"b", "c"}, {"c", "d"}]
hits_every_set({"b", "c"}, family)
hits_every_set({"a"}, family)

print("\\n")
#Q6
def build_disjointness_graph(d):
    f = {}
    for sets in d:
        for check in d:
            if d[sets].isdisjoint(d[check]):
                if (sets in f):
                    f[sets].append(check)
                else:
                    f[sets] = [check]
    return f

named_set = {'U1' : {'a','b'},'U2':{'c','d'},'U3':{'a','c'},'U4':{'e'}}
build_disjointness_graph(named_set)
