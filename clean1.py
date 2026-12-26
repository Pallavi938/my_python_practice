customers = [
    "  pallavi chavan ",
    "RAHUL SHARMA  ",
    " sneha patil "
]
count=0
for name in customers:

    clean_name=name.strip().title()
    print(clean_name)

    count+=1
    print("Tatal_customers:",count)