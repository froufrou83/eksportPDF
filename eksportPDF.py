import tkinter as tk
from tkinter import filedialog, messagebox
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import os

sciezka_czcionki = r"C:\Windows\Fonts\arial.ttf"
sciezka_czcionki_bold = r"C:\Windows\Fonts\arialbd.ttf"

if os.path.exists(sciezka_czcionki) and os.path.exists(sciezka_czcionki_bold):
    pdfmetrics.registerFont(TTFont('Arial', sciezka_czcionki))
    pdfmetrics.registerFont(TTFont('Arial-Bold', sciezka_czcionki_bold))
    CZCIONKA_NORMALNA = "Arial"
    CZCIONKA_POGRUBIONA = "Arial-Bold"
else:
    CZCIONKA_NORMALNA = "Helvetica"
    CZCIONKA_POGRUBIONA = "Helvetica-Bold"

def generuj_pdf():
    nazwa_produktu = entry_produkt.get().strip()
    try:
        cena_netto = float(entry_cena.get().replace(',', '.'))
    except ValueError:
        messagebox.showwarning("Błąd", "Wpisz poprawną cenę netto (liczbę)!")
        return
    
    try:
        vat_procent = float(entry_vat.get().replace(',', '.'))
    except ValueError:
        messagebox.showwarning("Błąd", "Wpisz poprawną stawkę VAT (liczbę)!")
        return

    if not nazwa_produktu:
        messagebox.showwarning("Błąd", "Wpisz nazwę produktu!")
        return

    vat_wartosc = (cena_netto * vat_procent) / 100
    cena_brutto = cena_netto + vat_wartosc

    sciezka = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("Pliki PDF", "*.pdf")],
        title="Zapisz fakturę jako..."
    )

    if sciezka:
        try:
            c = canvas.Canvas(sciezka, pagesize=A4)
            szerokosc, wysokosc = A4
            
            data_generacji = datetime.now().strftime("%d.%m.%Y %H:%M")

            c.setFont(CZCIONKA_POGRUBIONA, 20)
            c.drawString(100, wysokosc - 50, "FAKTURA UPROSZCZONA")
            
            c.setFont(CZCIONKA_NORMALNA, 10)
            c.drawString(400, wysokosc - 50, f"Data: {data_generacji}")
            
            c.line(100, wysokosc - 65, 500, wysokosc - 65)

            y_pozycja = wysokosc - 120
            
            c.setFont(CZCIONKA_POGRUBIONA, 12)
            c.drawString(100, y_pozycja, "Nazwa Produktu")
            c.drawString(320, y_pozycja, "Cena Netto")
            c.drawString(420, y_pozycja, "VAT (%)")
            c.drawString(490, y_pozycja, "VAT (zl)")
            c.drawString(100, y_pozycja - 20, "=" * 70)

            y_pozycja -= 50
            c.setFont(CZCIONKA_NORMALNA, 11)
            c.drawString(100, y_pozycja, nazwa_produktu)
            c.drawString(320, y_pozycja, f"{cena_netto:.2f} zl")
            c.drawString(420, y_pozycja, f"{vat_procent}%")
            c.drawString(490, y_pozycja, f"{vat_wartosc:.2f} zl")

            y_pozycja -= 15
            c.line(100, y_pozycja, 500, y_pozycja)

            y_pozycja -= 35
            c.setFont(CZCIONKA_POGRUBIONA, 12)
            c.drawString(300, y_pozycja, "SUMA:")
            c.drawString(420, y_pozycja, f"{cena_brutto:.2f} zl (brutto)")

            c.setFont(CZCIONKA_NORMALNA, 9)
            c.drawString(100, 50, "Wygenerowano za pomoca Generatora Faktur - Tkinter + ReportLab")

            c.save()
            messagebox.showinfo("Sukces", "Faktura PDF zostala utworzona pomyslnie!")
        except Exception as e:
            messagebox.showerror("Błąd", f"Wystąpił błąd: {e}")

root = tk.Tk()
root.title("Generator Faktur Uproszczonych")
root.geometry("420x380")

tk.Label(root, text="Generator Faktur Uproszczonych", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Nazwa Produktu:", font=("Arial", 10, "bold")).pack(pady=(10, 0))
entry_produkt = tk.Entry(root, width=40)
entry_produkt.pack(pady=5)

tk.Label(root, text="Cena Netto (zl):", font=("Arial", 10, "bold")).pack(pady=(10, 0))
entry_cena = tk.Entry(root, width=40)
entry_cena.pack(pady=5)

tk.Label(root, text="Stawka VAT (%):", font=("Arial", 10, "bold")).pack(pady=(10, 0))
entry_vat = tk.Entry(root, width=40)
entry_vat.insert(0, "23")
entry_vat.pack(pady=5)

btn_export = tk.Button(root, text="Generuj Fakture PDF", command=generuj_pdf, 
                       bg="#2980b9", fg="white", padx=20, pady=5, font=("Arial", 10, "bold"))
btn_export.pack(pady=20)

root.mainloop()