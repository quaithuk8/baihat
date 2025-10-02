# Ngày Này Năm Ấy 
# Nếu muốn có thêm nhạc khi chạy code thì bạn hãy tải nhạc về và đặt tên thành music.mp3 
# đặt nó cùng thư mục với file này rồi chạy code sẽ có nhạc khi chạy 
import sys, io, os, time, threading
_stdout, _stderr = sys.stdout, sys.stderr
sys.stdout, sys.stderr = io.StringIO(), io.StringIO()
import pygame
sys.stdout, sys.stderr = _stdout, _stderr


pygame.mixer.init()

# Mã màu ANSI 
class Mau:
    RESET = '\033[0m'
    DAM = '\033[1m'
    HONG_NHAT = '\033[38;2;255;150;170m'  
    XANH_NHAT = '\033[38;2;120;200;230m'  
    XANH_LA_NHAT = '\033[38;2;120;230;120m'  
    VANG_NHAT = '\033[38;2;255;230;150m'  
    TIM_NHAT = '\033[38;2;200;120;200m'  
    OAI_HUONG = '\033[38;2;200;200;250m'  
    BAC_HA = '\033[38;2;150;240;180m'  
    XANH_LUC_NHAT = '\033[38;2;180;255;255m'  

def xoa_man_hinh():
    os.system('cls' if os.name == 'nt' else 'clear')

def hieu_ung_chu(lyrics_list, start_time=None, char_speed=None):
    if start_time is None: 
        start_time = [0]*len(lyrics_list)
    if char_speed is None: 
        char_speed = [0.08]*len(lyrics_list)

    bat_dau = time.time()
    base_colors = [
        Mau.XANH_NHAT, Mau.TIM_NHAT, Mau.OAI_HUONG,
        Mau.BAC_HA, Mau.HONG_NHAT, Mau.XANH_LA_NHAT,
        Mau.XANH_LUC_NHAT, Mau.VANG_NHAT
    ]
    
    xoa_man_hinh()
    
    for idx, line in enumerate(lyrics_list):
        while time.time()-bat_dau < start_time[idx]:
            time.sleep(0.01)
        
        current_color = base_colors[idx % len(base_colors)]
        
        current_line = ""
        for i, char in enumerate(line):
            # Giữ hiệu ứng mờ dần nhưng màu base đậm hơn
            wave = (i / len(line)) * 0.8 + 0.2
            if current_color == Mau.XANH_NHAT:   r,g,b=int(120*wave),int(200*wave),int(230*wave)
            elif current_color==Mau.TIM_NHAT: r,g,b=int(200*wave),int(120*wave),int(200*wave)
            elif current_color==Mau.OAI_HUONG:      r,g,b=int(200*wave),int(200*wave),int(250*wave)
            elif current_color==Mau.BAC_HA:          r,g,b=int(150*wave),int(240*wave),int(180*wave)
            elif current_color==Mau.HONG_NHAT:   r,g,b=int(255*wave),int(150*wave),int(170*wave)
            elif current_color==Mau.XANH_LA_NHAT:  r,g,b=int(120*wave),int(230*wave),int(120*wave)
            elif current_color==Mau.XANH_LUC_NHAT:    r,g,b=int(180*wave),int(255*wave),int(255*wave)
            else:                                  r,g,b=int(255*wave),int(230*wave),int(150*wave)
            
            current_line += f"\033[38;2;{r};{g};{b}m{char}{Mau.RESET}"
            sys.stdout.write(f"\r{current_line}")
            sys.stdout.flush()
            time.sleep(char_speed[idx])
        
        print()

# HÀM NÀY DÙNG ĐỂ PHÁT NHẠC
def play_music():
    """Phát nhạc nền nếu file music.mp3 tồn tại"""
    if os.path.exists("music.mp3"):  # Dòng này kiểm tra file có tồn tại không
        pygame.mixer.music.load("music.mp3")
        pygame.mixer.music.play()

def show_lyrics():
    
    #  lời bài hát
    lyrics_list = [
        "Em đã xa anh mất rồi người ơi",
        "Lời hứa gió bay hết rồi người ơi",
        "Ta đến bên nhau để dạy nhau",
        "Yêu một ai thật chân thành",
        "Nhưng sự chân thành dành người đến sau",
        "Mưa nắng bão giông ý trời em ơi",
        "Thời gian cũng sẽ chữa lành anh thôi",
        "Người đã buông tay rồi",
        "Gửi gắm bao đôi lời",
        "\"Lòng chơi vơi\""
    ]


    start_time = [0, 3.0, 7.0, 10.0, 12.0, 14.0, 17.0, 22.0, 24.0, 25.0] 
    char_speed = [0.1, 0.1, 0.1, 0.07, 0.05, 0.07, 0.1, 0.05, 0.06, 0.05]

    # DÒNG NÀY TẠO LUỒNG PHỤ ĐỂ PHÁT NHẠC (chạy ngầm)
    threading.Thread(target=play_music, daemon=True).start()
    global_start = time.time()
    
    hieu_ung_chu(lyrics_list, start_time, char_speed)
    
    elapsed = time.time() - global_start
    if elapsed < 30: 
        time.sleep(30 - elapsed)
    
    # DÒNG NÀY DỪNG NHẠC KHI KẾT THÚC
    pygame.mixer.music.stop()

if __name__ == "__main__":
    show_lyrics()