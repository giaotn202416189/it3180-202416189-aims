def search_by_title(dvds, title):
    return [
        #actually it's ok already but i have to do this for the homework
        dvd for dvd in dvds
        if title.lower() in dvd.title.lower()
    ]