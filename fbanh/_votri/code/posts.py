import json,random
from content import *
from build import ORD
E1={'race':'🏁','elim':'🌀','plinko':'🎯','esc':'🚪','mul':'😵','grow':'🎈','pour':'🫙','race0':'🪨🍅🥚🍋🥟'}
Q={'race':['Đứa bạn chọn về thứ mấy? Khai thật ở bình luận nhé 👇','Chọn trước rồi hãy xem. Ai đổi ý giữa chừng là gian lận 👀','Về nhất không có thưởng, về cuối cũng không sao 😌','Bạn đoán đúng không? Đúng thì cũng vậy thôi 😂','Trận sau muốn thấy đứa nào đua, gọi tên nó xuống đây 👇'],
'elim':['Đứa bạn chọn rơi thứ mấy? 👇','Còn lại một mình, vui hay buồn nhỉ 🤔','Ai đoán trúng đứa cuối cùng thì điểm danh nào ✋','Rủ một người vào chọn cùng, ai thua đi mua nước 🧋'],
'plinko':['Bạn ra kết quả gì? Có dám làm theo không? 👇','Gắn tên người cần câu trả lời này vào đây 😂','Kết quả rất khoa học, miễn khiếu nại 🧪','Muốn hỏi câu gì nữa, viết xuống đây, mình thả hộ cho 👇'],
'esc':['Bạn có nghiêng đầu theo nó không? Khai thật đi 😂','Đoán xem nó mất bao nhiêu giây mới ra được 👇','Nhìn nó mà thấy giống mình sáng thứ hai 🫠'],
'mul':['Đoán con số cuối cùng trước khi xem hết nhé 👇','Mọi chuyện vẫn trong tầm kiểm soát. Chắc thế 🫠','Dừng ở bao nhiêu là vừa? 👇'],
'grow':['Đợi đến lúc nó vừa khít. Đáng lắm 😌','Xem đến cuối đi, dễ chịu lạ thường 🫶','Ai cũng có lúc thấy mình hơi chật 😂'],
'pour':['Viết con số bạn đoán trước khi xem đáp án nhé 👇','Ai đoán lệch dưới 5 thì tự hào đi, không có quà đâu 😂','Đoán số đi, đừng xem trước đáp án 👀']}
def post(n):
    t,i=ORD[n-1]
    if t=='race0':return 'Chọn một đứa đi. Đừng hỏi tại sao. '+E1[t]+'\n\nĐứa bạn chọn về thứ mấy? Khai thật ở bình luận nhé 👇\n\n#votri #gietthoigian #giaiduavotri'
    R={'race':RACE,'elim':ELIM,'plinko':PLIN,'esc':ESC,'mul':MUL,'grow':GROW,'pour':POUR}[t]
    tag={'race':'#giaiduavotri','elim':'#loaidan','plinko':'#quyetdinhho','esc':'#thoatvong','mul':'#nhandoi','grow':'#vuakhit','pour':'#doanso'}[t]
    return f'{R[i][0]} {E1[t]}\n\n{Q[t][i%len(Q[t])]}\n\n#votri #gietthoigian {tag}'
if __name__=='__main__':
    open('BAI_DANG_120_VO_TRI.txt','w').write('\n\n'.join(f'=== {n} ===\n{post(n)}' for n in range(1,121)))
    print(post(5));print(len({post(n) for n in range(1,121)}))
