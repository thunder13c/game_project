def login():
    
    for i in range(3):
        user_id = input('ID를 입력하세요: ')
        user_pw = input('PASSWORD를 입력하세요: ')
        
        if user_id == correct_id and user_pw == correct_pw:
            print('로그인에 성공하였습니다!')
            return True
        else:
            print('⚠️ ID 또는 PASSWORD가 틀렸습니다. ⚠️')
    
    print('3회 틀렸습니다. 1분 후 다시 시도해주세요!')
    return False



def print_menu():
    print()
    print('1. 게임 시작')
    print('2. 랭킹 보기')
    print('3. 게임 종료')
    print()



def input_number():
    while True:
        try:
            print()
            option = int(input('메뉴를 선택하세요: \n(게임 1번, 랭크 2번, 종료 3번)'))
        except ValueError:
            print('진행할 프로그램을 숫자로 입력해주세요.')



def random_word():
    words = ["python","apple","banana","school","computer"]
    #answer = 'python'
    answer = random.choice(words)
    #print(answer)
    print('게임을 시작합니다.')
    showing = '-'*len(answer)
    life = len(answer)*2

    return answer, showing, life



def game_detail_1(life, answer, showing, history):

    while 0 < life < len(answer)*2+1 :
            print()
            print(' '.join(showing))
            guess = '0'
            print()
            history.sort()
            if len(history) == 0:
                print('입력한 글자: 아직 없음')
            else:
                print('입력한 글자:', end = ' ')
                for i in range(len(history)):
                    print(history[i], end=' ')
                print()
            print('남은 기회:', '❤️ '*life, f'{life}회')
            guess = input('글자(알파벳)를 입력하세요: ')
            guess.lower()

    return guess



def game_detail_2(guess, history, answer):

    if (guess in history):
        print('⚠️ 이미 입력한 문자입니다. 재입력하세요! ⚠️')

        
    elif (guess.isalpha() != True):
        print('⚠️ 알파벳으로 재입력하세요! ⚠️')

        
    elif guess not in answer:
        life -= 1
        count += 1
        print('🥲 정답에 포함되지 않은 글자입니다... 🥲')
        history.append(guess)
        print('')

    else:
        correct(answer, guess, history)


    return history



def correct(answer, guess, history):

    life -= 1
    count += 1

    new_showing = []
    for i in range(len(answer)):
        if answer[i] == guess:
                new_showing += guess
        else:
                new_showing += showing[i]
    showing = new_showing         
    history.append(guess)

    selected_word = []
    selected_word.append(answer)
    print('정답!')


def game_ending(life, showing, count, selected_word ):

    if (life == 0) and ('-' in showing):
        print('😵 도전 실패... life가 모두 소진되었습니다. 😵')
    elif (life != 0) and ('-' not in showing):
        print('🙌 도전 성공! 🙌')
        name = input('명예의 전당에 오를 닉네임을 입력해주세요!:')
        ranking.append([count, name, selected_word])
        ranking.sort()
        print()



def hangman_game():
        
    answer, showing, life = random_word()
    count = 0
    history = []

    while True:
        guess = game_detail_1(life, answer, showing, history)
        history = game_detail_2(guess, history, answer)
        game_ending()



def rank(ranking):
    if len(ranking) == 0:
        print()
        print('등록된 기록이 없습니다.')
        return
    
    ranking.sort(key=lambda x: (x['tries'], x['name']))

    print()
    print('=====명예의 전당=====')
    for i in range(min(3, len(ranking))): #min 함수 활용
        print(f'{i+1}위 {ranking[i][1]}님 {ranking[i][2]} {ranking[i][0]}회 기록')
    print('===================')
    print()



def main():

    if not login():
        return

    while True:
        print_menu()
        option = input_number()

        if option == 1:
            rank = hangman_game()
            ranking.append(rank)

        elif option ==2:
            rank(ranking)

        else: 
            break

    print('게임을 종료합니다.')


import random
correct_id = 'yerin'
correct_pw = '0813'
ranking = []
main()