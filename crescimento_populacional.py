pop_a = 80000
pop_b = 200000
taxa_a = 0.03
taxa_b = 0.015
anos = 0

while pop_a < pop_b:
    pop_a += pop_a * taxa_a
    pop_b += pop_b * taxa_b
    anos += 1

print(f"Serão necessários {anos} anos para que a população do país A ultrapasse ou iguale a população do país B.")
print(f"População Final do País A: {pop_a:,.0f} habitantes")
print(f"População Final do País B: {pop_b:,.0f} habitantes")

#Fernando Rossoni Fernandes
