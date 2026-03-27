import instaloader
import tkinter as tk
from tkinter import messagebox

def download_post():
    username = entry_username.get()
    ig_username = entry_ig_username.get()
    ig_password = entry_ig_password.get()

    try:
        # Instaloader nesnesi oluştur
        bot = instaloader.Instaloader()

        # Instagram'a giriş yap
        bot.login(ig_username, ig_password)

        # Hedef profil bilgisi
        profile = instaloader.Profile.from_username(bot.context, username)
        posts = profile.get_posts()

        # Gönderileri indir (örnek: ilk 5 gönderi)
        for index, post in enumerate(posts, 1):
            if index > 5:
                break
            bot.download_post(post, target=f"{profile.username}_{index}")

        messagebox.showinfo("Başarılı", "Gönderiler başarıyla indirildi.")

    except Exception as e:
        messagebox.showerror("Hata", str(e))

# Arayüz
root = tk.Tk()
root.title("Instagram Gönderi İndirici")
root.geometry("350x300")

# Hedef kullanıcı adı
tk.Label(root, text="Hedef Instagram Kullanıcı Adı").pack(pady=5)
entry_username = tk.Entry(root, width=30)
entry_username.pack()

# Giriş için kendi kullanıcı adın
tk.Label(root, text="Giriş Instagram Kullanıcı Adı").pack(pady=5)
entry_ig_username = tk.Entry(root, width=30)
entry_ig_username.pack()

# Giriş için şifre
tk.Label(root, text="Instagram Şifren").pack(pady=5)
entry_ig_password = tk.Entry(root, show="*", width=30)
entry_ig_password.pack()

# İndirme Butonu
tk.Button(root, text="Gönderileri İndir", command=download_post).pack(pady=20)

root.mainloop()
