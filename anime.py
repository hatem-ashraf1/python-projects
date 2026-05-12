import random  # (1) Import the random library

def random_power_upgrade(current_power):
    
    # (2) Generate a random integer between 1000 and 5000 (the bonus power)
    # (توليد رقم صحيح عشوائي بين 1000 و 5000 كنقاط قوة إضافية)
    random_bonus = random.randint(1000, 5000)
    
    # (3) Add the random bonus to the original power
    # (إضافة القوة العشوائية للقوة الأصلية)
    new_power = current_power + random_bonus
    
    # Print a fun message
    print(f"The hero trained hard and gained: {random_bonus} bonus power points!")
    
    # The function returns the new power level
    return new_power

# ------------ Testing the Function on Goku ------------
# (اختبار الدالة على جوكو)

goku_original_power = 95000
goku_new_power = random_power_upgrade(goku_original_power)

print(f"Goku's original power: {goku_original_power}")
print(f"Goku's final power after training: {goku_new_power}")

# ------------ Testing the Function on Tanjiro ------------
# (اختبار الدالة على تانجيرو)

tanjiro_original_power = 7000
tanjiro_new_power = random_power_upgrade(tanjiro_original_power)

print(f"\nTanjiro's original power: {tanjiro_original_power}")
print(f"Tanjiro's final power after training: {tanjiro_new_power}")