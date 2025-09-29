import sqlite3


def wight_count(cls):
    conn = sqlite3.connect("../data/db.sqlite3")
    cursor = conn.cursor()

    sql1 = '''
        SELECT count(*)
        FROM meteorite_migration
        where C4T = ?
        and ? <= "Wt.(g)"
        and "Wt.(g)" < ?
    '''

    sql2 = '''
        SELECT count(*)
        FROM meteorite_migration
        where C4T = '?'
        and ? <= "Wt.(g)"
        and "Wt.(g)" < ?
    '''

    limit = 1000
    wstep = 10
    for i in range(0, limit, wstep):
        cursor.execute(sql1, (cls, i, i + 10))
        result = cursor.fetchone()
        print(cls, i, result[0])

    cursor.execute(sql1, (cls, limit - wstep, limit))
    result = cursor.fetchone()
    print(cls, limit, result[0])


def main():
    meteo_class = []
    meteo_class.append("L2")
    meteo_class.append("LL")
    meteo_class.append("L3")
    meteo_class.append("H3")
    meteo_class.append("DIO")
    meteo_class.append("EUC")
    meteo_class.append("CM")
    meteo_class.append("LL3")
    meteo_class.append("HOW")
    meteo_class.append("CO")
    meteo_class.append("URE")
    meteo_class.append("E")
    meteo_class.append("IRON")
    meteo_class.append("LOD")
    meteo_class.append("MARTIAN")
    meteo_class.append("LUNAR")
    meteo_class.append("CR")
    meteo_class.append("CV")
    meteo_class.append("CK")
    meteo_class.append("R")
    meteo_class.append("ACA")
    meteo_class.append("MES")
    meteo_class.append("EH")
    meteo_class.append("WIN")
    meteo_class.append("HED")
    meteo_class.append("CH")
    meteo_class.append("PAL")
    meteo_class.append("L/LL")
    meteo_class.append("AUB")
    meteo_class.append("ANG")

    for cls in meteo_class:
        wight_count(cls)


if __name__ == "__main__":
    main()