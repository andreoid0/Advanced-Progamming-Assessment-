staff = ["Jan", "Aaron", "Mc", "Tristan", "Wilhelm",
         "Jan", "Aaron", "Tristan", "Mc", "Wilhelm", "Jan", "Aaron"]

count_dict = {}

for name in staff:
    if name in count_dict:
        count_dict[name] += 1
    else:
        count_dict[name] = 1

print("Item count:")
for key, value in count_dict.items():
    print(f"{key}: {value}")
