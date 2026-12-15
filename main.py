#Q1: User se ek sentence input lo.

user_sentence_input = input("enter your sentence: ")
#Q2: Sentence ko words ki list mein badlo. Har word alag item hona chahiye.

words_list = user_sentence_input.split()

print(words_list)

#Q3:List ke saare words for loop se ek-ek karke print karo.

for item in words_list:
    print(item)  

#Q4: User se ek number lo: minimum word length. Us input ko integer mein badlo.  

uzer_enter_input_nbr = int(input("minimum word length: "))  

#Q5: Loop chala kar sirf woh words print karo jo minimum length ke barabar ya usse lambe hon.
#use len()
for item in words_list:
    if len(item) >= uzer_enter_input_nbr:
        print(item)

#Q6: Sirf woh words print karo jo “a” ya “A” letter se shuru hote hain.
#Hint: string ka pehla character check karo.

string_lis_list = [ ] 

for item in words_list:
    if item.startswith('a') or item.startswith('A'):
        string_lis_list.append(item)

print(string_lis_list)


#Q7: Upar ke dono rules ek saath lagao: word minimum length ka ho aur “a” se shuru hota ho.
string_list = []
for item in words_list:
    if len(item) >= uzer_enter_input_nbr  and (item.startswith('a') or item.startswith('A')):
        string_list.append(item)
print(string_list)

#Q8: akhir mein count karo ke kitne words tumhare rules par poore utare. 
# Count ko 0 se shuru karke matching word milne par 1 barhao.

count = 0
for item in string_list:
    if item:
        count = count +1
print(count)        