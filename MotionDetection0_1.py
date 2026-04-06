import cv2

kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

ret, pierwsza_klatka = kamera.read()

if not ret:
    print("Nie udało się pobrać pierwszej klatki.")
    kamera.release()
    cv2.destroyAllWindows()
    exit()

poprzednia_szara = cv2.cvtColor(pierwsza_klatka, cv2.COLOR_BGR2GRAY)
poprzednia_szara = cv2.GaussianBlur(poprzednia_szara, (21, 21), 0)

while True:
    ret, klatka = kamera.read()

    if not ret:
        print("Nie udało się pobrać obrazu.")
        break

    aktualna_szara = cv2.cvtColor(klatka, cv2.COLOR_BGR2GRAY)
    aktualna_szara = cv2.GaussianBlur(aktualna_szara, (21, 21), 0)

    roznica = cv2.absdiff(poprzednia_szara, aktualna_szara)
    _, prog = cv2.threshold(roznica, 25, 255, cv2.THRESH_BINARY)

    kontury, _ = cv2.findContours(prog, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for kontur in kontury:
        if cv2.contourArea(kontur) < 500:
            continue

        x, y, szerokosc, wysokosc = cv2.boundingRect(kontur)
        cv2.rectangle(klatka, (x, y), (x + szerokosc, y + wysokosc), (0, 255, 0), 2)

    cv2.imshow("Detekcja ruchu", klatka)
    cv2.imshow("Maska ruchu", prog)

    poprzednia_szara = aktualna_szara

    if cv2.waitKey(1) == ord('q'):
        break

kamera.release()
cv2.destroyAllWindows()
