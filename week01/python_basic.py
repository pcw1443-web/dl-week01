a = 3
b = 4

# 1. 산술 연산
print("---산술 연산 ---")
print(a** b)    #지수승
print(a % b)    #나머지
print(a // b)   #몫

# 2. 문자열 다루기
print("\n--- 문자열 ---")
s1 = 'Hello Python'
head = "Python"
tail = "is fun"
print(head + tail)
print(head * 2)

# 3. 문자열 인덱싱 및 슬라이싱
a = "Now is better than never"
print(a[0])      # N
print(a[-1])     # r   
print(a[0:3])    # Now

# 4. 리스트(List)
print("\n--- 리스트 ---")
a = [1, 2, 3]
b = ['Life', 'is', 'fun']
a[2] = 99       # 수정
print(a)     
a.append(5)     # 추가
print(a)

# 5. 딕셔너리(Dictionary)
print("\n--- 딕셔너리 ---")
dic = {'name' : 'Hong', 'phone': '01012345678', 'birth': '0814'}
print(dic['name'])
print(dic.keys())

# 6. 제어문 (if, for, while)
print("\n--- 제어문 ---")
money = 1300
if money >= 1200:
    print("버스를 탈 수 있습니다")
test_list = ['one', 'two', ' three']
for i in test_list:
    print(i + '!')

# 7.함수 정의 
print("\n--- 함수 ---")
def sum1(a, b):
    return a + b
print(sum1(10, 20))

# 8. 파일 입출력 (실행 시 example.txt 파일이 생성됨)
print("\n--- 파일 입출력 ---")
with open('example.txt','w') as f:
    f.write("Now is better than never")
print("파일 쓰기 완료")