def search_by_category(dvds, category):
    return [
        dvd for dvd in dvds
        if dvd.category.lower() == category.lower()
    ]

def search_by_title(dvds, title):
    return [
        #actually it's ok already but i have to do this for the homework
        dvd for dvd in dvds
        if title.lower() in dvd.title.lower()
    ]