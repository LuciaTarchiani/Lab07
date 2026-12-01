from database.meteo_dao import MeteoDao


class Model:
    def __init__(self):
        self._all_situazioni = self.get_all_situazioni()


    def get_all_situazioni(self):
        # il metodo del DAO mi fornisce tutte le sitauzioni della tabella,
        # dovrò poi filtrare io nel model solo le informazioni che mi interessano
        return MeteoDao.get_all_situazioni()

    def get_media_umidita(self, mese):
        genova = []
        milano = []
        torino = []
        for s in self._all_situazioni:
            if s.data.month == mese:
                if s.localita == "Genova":
                    genova.append(s.umidita)
                if s.localita == "Milano":
                    milano.append(s.umidita)
                else:
                    torino.append(s.umidita)

        media_genova = sum(genova) / len(genova)
        media_milano = sum(milano) / len(milano)
        media_torino = sum(torino) / len(torino)

        return(media_genova,media_milano,media_torino)





