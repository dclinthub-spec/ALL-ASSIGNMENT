# Question Number 3: Vowels Count and Calculation
my_name = "Joseph Clinton"
mothers_name = "Loveth Gold"
street = "No 3 Umuogo Street Umuakwu Nsulu"

combined = (my_name + mothers_name + street).replace(" ", "")

total_chars = len(combined)
unique_letters = set(combined.lower())

vowels = {"a", "e", "i", "o", "u"}
vowel_count = sum(1 for ch in combined.lower() if ch in vowels)
vowel_percentage = (vowel_count / total_chars) * 100

letter_counts = {}
for ch in combined.lower():
    letter_counts[ch] = letter_counts.get(ch, 0) + 1

most_repeated = max(letter_counts, key=letter_counts.get)
has_all_vowels = vowels.issubset(unique_letters)

print("VOWEL DNA REPORT")
print(f"Combined string      : {combined}")
print(f"Total characters     : {total_chars}")
print(f"Unique letters       : {sorted(unique_letters)}")
print(f"Vowel percentage     : {vowel_percentage:.2f}%")
print(f"Most repeated letter : '{most_repeated}' ({letter_counts[most_repeated]} times)")
print(f"Contains all vowels  : {has_all_vowels}")

print()

# Assignment Question number 4:
# During my last shopping at De Choice Aba Abia State
# Where i shopped few things for my upkeep
receipt = [
    ("Riggs",        2, 4333, "Non-Food"),  # Fixed: was "Non food"
    ("Extract Soap", 5, 1200, "Non-Food"),  # Fixed: was "Non food"
    ("Smart 511",    1, 7500, "Non-Food"),  # Fixed: was "None food"
    ("Dish Soap",    1,  500, "Non-Food"),
    ("Sardine Bread",2,  800, "Food"),      # Fixed typo: "Sadine" -> "Sardine"
    ("Mini Cake",    1, 5500, "Food"),
]

VAT_RATE = 0.075
FLAG_THRESHOLD = 5000

print("=" * 60)
print("                      SUPERMARKET RECEIPT")
print("=" * 60)

categories = set(item[3] for item in receipt)

subtotal_no_tax = 0
subtotal_with_tax = 0

for category in sorted(categories):
    print(f"\n[{category}]")
    category_subtotal = 0
    for name, qty, price, cat in receipt:
        if cat == category:
            line_total = qty * price
            category_subtotal += line_total
            flag = "  <-- HIGH VALUE!" if line_total > FLAG_THRESHOLD else ""
            print(f"  {name:<15} x{qty:<3} @ ₦{price:>7,.2f} = ₦{line_total:>9,.2f}{flag}")
    print(f"  {'Subtotal':<15}{'':>21}₦{category_subtotal:>9,.2f}")

    subtotal_no_tax += category_subtotal

    # VAT applies only to Non-Food items
    if category != "Food":
        subtotal_with_tax += category_subtotal * (1 + VAT_RATE)  # Fixed: was garbled text
    else:
        subtotal_with_tax += category_subtotal

vat_amount = subtotal_with_tax - subtotal_no_tax

print("\n" + "=" * 60)
print(f"  Unique categories     : {len(categories)} -> {categories}")
print(f"  Grand total (no tax)  : ₦{subtotal_no_tax:>9,.2f}")
print(f"  VAT ({VAT_RATE*100:.1f}% on Non-Food) : ₦{vat_amount:>9,.2f}")
print(f"  Grand total (with tax): ₦{subtotal_with_tax:>9,.2f}")
print("=" * 60)