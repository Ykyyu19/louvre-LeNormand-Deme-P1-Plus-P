def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]
    elif type_affaire == "mise_en_scene":
        return ["I01", "I02", "I03", "I04","I05","I06","I07","I08"]
    else :
        return ["I01", "I02", "I03", "I04","I05","I06","I07"]

def _cibles(role,verite):
    implique=[]
    innocente=[]
    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if verite["complice"] != None:
            implique.append(verite["complice"])
        else:
            implique.append(verite["coupable_principal"])
    elif:
        role =="empreinte_gants" or role =="chronologie_trou":
        implique.append(verite["coupable_principal"])
    elif role == "extrait_camera":
        if verite["type_affaire"]=="mise_en_scene":
            implique.append(verite[""])


