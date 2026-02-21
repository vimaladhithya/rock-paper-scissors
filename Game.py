import cv2 as cv
import cvzone
from cvzone.HandTrackingModule import HandDetector
import time
import random

cap = cv.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

detector = HandDetector(maxHands=1)

initial_time = 0
start_game = False
state_result = False

imageAI = None
random_number = None
playermove = "None"

player_score = 0
ai_score = 0

while True:


    imgsps = cv.imread("Resources/SPS.png")

    success, frame = cap.read()
    if not success:
        break
    frame = cv.resize(frame, (408, 444))

    hands, frame = detector.findHands(frame)
    imgsps[101:545, 687:1095] = frame

    if start_game:
        timer = time.time() - initial_time
        if not state_result:
            if timer < 3:
                cv.putText(imgsps, str(int(timer) + 1),(555, 355),cv.FONT_HERSHEY_PLAIN,6, (255, 0, 255), 6)
            else:
                state_result = True

                random_number = random.randint(1, 3)

                imageAI = cv.imread(f"Resources/{random_number}.png",cv.IMREAD_UNCHANGED)

                imageAI = cv.resize(imageAI, (438, 431))

                if hands:
                    hand = hands[0]
                    fingers = detector.fingersUp(hand)

                    if fingers == [0, 0, 0, 0, 0]:
                        playermove = "Rock"
                    elif fingers == [1, 1, 1, 1, 1]:
                        playermove = "Paper"
                    elif fingers == [0, 1, 1, 0, 0]:
                        playermove = "Scissors"
                    else:
                        playermove = "Unknown"
                else:
                    playermove = "None"

                if random_number == 1:
                    ai_move = "Rock"
                elif random_number == 2:
                    ai_move = "Paper"
                else:
                    ai_move = "Scissors"

                print("Player:", playermove)
                print("AI:", ai_move)
                if playermove != "Unknown" and playermove != "None":
                    if playermove == ai_move:
                        print("Draw")
                    elif (playermove == "Rock" and ai_move == "Scissors") or (playermove == "Paper" and ai_move == "Rock") or (playermove == "Scissors" and ai_move == "Paper"):
                        player_score += 1
                        print("Player Wins!")
                    else:
                        ai_score += 1
                        print("AI Wins!")

        if state_result and imageAI is not None:
            imgsps = cvzone.overlayPNG(imgsps, imageAI, (57, 110))
    
    cv.putText(imgsps, f"Player: {player_score}",(80, 60),cv.FONT_HERSHEY_DUPLEX,1.5, (0, 255, 0), 2)

    cv.putText(imgsps, f"AI: {ai_score}",(80, 100), cv.FONT_HERSHEY_DUPLEX, 1.5, (0, 0, 255), 2)

    cv.imshow("SPS", imgsps)

    key = cv.waitKey(1)

    if key == ord("s"):
        start_game = True
        state_result = False
        initial_time = time.time()
        imageAI = None
        playermove = "None"

    if key == ord("q"):
        break

cap.release()
cv.destroyAllWindows()
