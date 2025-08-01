#bir
ism = input("isminni krt")
familiya = input("Familyangni krt")
ohri = f"{ism.upper()} {familiya.upper()}"
print("ohri:", ohri)
#ikki
gap = input("gap yoz")
harf_son = sum(1 for belgi in gap if belgi.isalpha())
print("har flar soni", harf_son)
#uch
#3
a=input("Tex yozin: ")
print("tex indexsi: ",a.index("a"))
#tort
matn = input("yozuni krt")
tozalangan_matn = matn.replace(" ", "")
print("bosh joylarni yozuvi", tozalangan_matn)
#beshinch
matn = input("yozuni krt ")
sozlar = matn.split()
teskari_joylashgan = " ".join(reversed(sozlar))
print("teskari yozuni yoz", teskari_joylashgan)