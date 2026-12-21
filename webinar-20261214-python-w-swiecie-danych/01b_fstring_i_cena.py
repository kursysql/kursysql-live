product_name = "Sport-100 Helmet, Red"
unit_price = 35.0
order_qty = 2
sample_total = 12345.5

print("Produkt: {product_name}")
print(f"Produkt: {product_name}")
print(f"Cena: {unit_price} zł")
print(f"Cena: {unit_price:.2f} zł")

# Kolejne sposoby zapisu tej samej wartości.
print(f"Cena bez miejsc dziesiętnych: {unit_price:.0f} zł")
print(f"Cena z zerami z przodu: {unit_price:08.2f} zł")
print(f"Ilość w polu czteroznakowym: {order_qty:04d}")
print(f"Grupowanie tysięcy przecinkiem: {sample_total:,.2f}")
print(f"Grupowanie tysięcy podkreśleniem: {sample_total:_.2f}")
amount_with_spaces = f"{sample_total:,.2f}".replace(",", " ")
print(f"Grupowanie tysięcy spacją: {amount_with_spaces}")

# Polski przecinek dziesiętny przy kwocie bez grupowania tysięcy.
price_text = f"{unit_price:.2f}".replace(".", ",")
print(f"Cena z przecinkiem dziesiętnym: {price_text} zł")
