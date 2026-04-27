from atproto import Client

# Giriş Bilgileri
HANDLE = "becaecosystem.bsky.social"
APP_PASSWORD = "2222-1111-0000-1111"

client = Client()
client.login(HANDLE, APP_PASSWORD)

def hayalet_yorumlari_bul(post_url):
    try:
        # Post ID'sini ayıkla
        post_id = post_url.split('/')[-1]
        profile = client.get_profile(actor=HANDLE)
        uri = f"at://{profile.did}/app.bsky.feed.post/{post_id}"

        # Thread'i derinlemesine çek
        thread = client.get_post_thread(uri=uri, depth=10)
        
        print(f"\n--- Analiz Edilen Post: {post_id} ---")
        
        if not hasattr(thread.thread, 'replies') or not thread.thread.replies:
            print("Görünürde hiçbir veri yok. Yorum silinmiş veya yazan kişi sizi engellemiş olabilir.")
            return

        for i, reply in enumerate(thread.thread.replies, 1):
            # Normal Post Kontrolü
            if hasattr(reply, 'post'):
                author = reply.post.author.handle
                text = reply.post.record.text
                print(f"{i}. YORUM -> @{author}: {text}")
            
            # Engellenmiş veya Silinmiş Post Kontrolü
            elif reply.type == 'app.bsky.feed.defs#blockedPost':
                print(f"{i}. YORUM -> [İçerik Gizli: Bu kullanıcı sizi engellemiş veya siz onu engellemişsiniz]")
            
            elif reply.type == 'app.bsky.feed.defs#notFoundPost':
                print(f"{i}. YORUM -> [İçerik Silinmiş: Kullanıcı yorumu kaldırmış]")
            
            else:
                print(f"{i}. YORUM -> [Bilinmeyen Durum: Veri çekilemiyor]")

    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    # Gönderdiğin yeni link
    link = "https://bsky.app/profile/becaecosystem.bsky.social/post/3mki7urb4tc2t"
    hayalet_yorumlari_bul(link)