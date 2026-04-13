my_dicc = {"k1":10, "k2":20, "k3":30, "k4":40, "k5":"c"}

for k in my_dicc:
    if my_dicc[k] =="c":
        print(k)



# 2) Aşağıdaki listedeki sayılardan sadece çift sayı olanları başka bir listeye kaydeden bir kod yazınız.

my_numbers = [1,2,3,4,5,6,19,20,32,21,20,1111,23,24]

mylist = list();
for n in my_numbers:
    if n%2==0:
        mylist.append(n)
        print(n)

print(mylist)


# 3) Tüm dairelerin çevresini içeren başka yeni bir liste oluşturunuz. (İpucu: 2 * pi * r)  Pi 3.14 alınabilir.

r_list = [3,2,5,8,4,6,9,12]

my_r_list =list();

for n in r_list:
    my_r_list.append(2*3.14*n);


print(my_r_list)



# 4) Aşağıdaki listede isim - yaş eşleşmelerinin bulunduğu yapılar mevcuttur. Sadece yaşların olduğu yeni ve ayrı bir liste oluşturunuz.

age_name_list = [("Ahmet",30),("Ayse",24),("Mehmet",40),("Fatma",29)]

my_age_list =list();
for name, age in age_name_list:
   my_age_list.append(age)

print(my_age_list)



