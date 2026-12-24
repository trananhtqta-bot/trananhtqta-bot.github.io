# id: (tên trên hình, dẫn đầu, đứng cuối, thắng)
C={
'da':('CỤC ĐÁ','Cục đá dẫn đầu. Nó không hề cố gắng.','Cục đá đứng cuối. Nó chưa hiểu chuyện gì đang xảy ra.','Cục đá thắng. Nó không có cảm xúc gì.'),
'trung':('TRỨNG','Quả trứng dẫn đầu. Chạy mà cứ sợ vỡ.','Quả trứng đứng cuối. An toàn là trên hết.','Quả trứng thắng. Vẫn còn nguyên vỏ.'),
'bao':('BÁNH BAO','Bánh bao dẫn đầu. Chắc trong nhân có động cơ.','Bánh bao đứng cuối. Nó đang bận nguội dần.','Bánh bao thắng. Phần thưởng là được hấp lại.'),
'cachua':('CÀ CHUA','Cà chua dẫn đầu. Không ai biết nó vội đi đâu.','Cà chua đứng cuối. Nó tức đến đỏ cả mặt.','Cà chua thắng. Nó vẫn chưa hết giận.'),
'chanh':('CHANH','Quả chanh dẫn đầu. Mặt vẫn chua như thường.','Quả chanh đứng cuối. Đời nó vốn đã chua rồi.','Quả chanh thắng. Nụ cười thì vẫn chưa có.'),
'cam':('CAM','Quả cam dẫn đầu. Tình hình rất là cam go.','Quả cam đứng cuối. Thôi thì đành cam chịu.','Quả cam thắng. Nó đã vắt kiệt sức mình.'),
'duahau':('DƯA HẤU','Dưa hấu dẫn đầu. Bụng to nhưng chạy nhanh.','Dưa hấu đứng cuối. Nó đang chờ được giải cứu.','Dưa hấu thắng. Cả ruột lẫn vỏ đều vui.'),
'toi':('CỦ TỎI','Củ tỏi dẫn đầu. Vì không ai dám lại gần.','Củ tỏi đứng cuối. Ai cũng chạy trước vì mùi.','Củ tỏi thắng. Mọi người chúc mừng từ xa.'),
'hanh':('CỦ HÀNH','Củ hành dẫn đầu. Mấy đứa phía sau đang chảy nước mắt.','Củ hành đứng cuối. Nó có rất nhiều lớp tâm sự.','Củ hành thắng. Cả khán đài rơi nước mắt.'),
'khoai':('KHOAI TÂY','Khoai tây dẫn đầu. Ca này đúng là khoai.','Khoai tây đứng cuối. Nó vốn quen nằm một chỗ.','Khoai tây thắng. Tối nay nó được lên đĩa.'),
'dua':('QUẢ DỪA','Quả dừa dẫn đầu. Đầu cứng nên không biết sợ.','Quả dừa đứng cuối. Trong đầu nó toàn là nước.','Quả dừa thắng. Trong đầu nó vẫn toàn là nước.'),
'xoi':('NẮM XÔI','Nắm xôi dẫn đầu. Nó dính chặt lấy vị trí số một.','Nắm xôi đứng cuối. Chắc là nó bị dính đường.','Nắm xôi thắng. Thế là chắc bụng rồi.'),
'ran':('BÁNH RÁN','Bánh rán dẫn đầu. Trơn là nhờ nhiều dầu.','Bánh rán đứng cuối. Nó đang chờ ráo dầu.','Bánh rán thắng. Một chiến thắng giòn tan.'),
'trungthu':('BÁNH TRUNG THU','Bánh trung thu dẫn đầu. Sai mùa nhưng vẫn chạy.','Bánh trung thu đứng cuối. Nó còn đợi đến tháng tám.','Bánh trung thu thắng. Cái hộp vẫn đắt hơn cái bánh.'),
'keo':('VIÊN KẸO','Viên kẹo dẫn đầu. Cuộc đời nó quá ngọt.','Viên kẹo đứng cuối. Nó đang tan dần.','Viên kẹo thắng. Nha sĩ cũng phải vỗ tay.'),
'cucao':('CÚC ÁO','Cúc áo dẫn đầu. Ở đâu đó có cái áo đang hở.','Cúc áo đứng cuối. Nó vừa nhớ cái áo cũ.','Cúc áo thắng. Cái áo vẫn chưa biết tin.'),
'xu':('ĐỒNG XU','Đồng xu dẫn đầu. Tiền đi lúc nào cũng nhanh.','Đồng xu đứng cuối. Tiền về lúc nào cũng chậm.','Đồng xu thắng. Giàu rồi, được hẳn một xu.'),
'tay':('CỤC TẨY','Cục tẩy dẫn đầu. Nó xóa sạch đối thủ.','Cục tẩy đứng cuối. Nó muốn xóa đi làm lại.','Cục tẩy thắng. Nhưng lịch sử sẽ bị xóa.'),
'gach':('VIÊN GẠCH','Viên gạch dẫn đầu. Vuông mà lăn rất tròn vai.','Viên gạch đứng cuối. Vuông thì lăn kiểu gì.','Viên gạch thắng. Nhà thì vẫn chưa xây xong.'),
'chung':('BÁNH CHƯNG','Bánh chưng dẫn đầu. Nó muốn về trước Tết.','Bánh chưng đứng cuối. Nấu mười tiếng nên nó quen chậm.','Bánh chưng thắng. Tết này ăn đến tháng ba.'),
'dau':('ĐẬU PHỤ','Đậu phụ dẫn đầu. Mềm nhưng không hề yếu.','Đậu phụ đứng cuối. Nó còn đi tìm mắm tôm.','Đậu phụ thắng. Mắm tôm rất tự hào.'),
'xucxac':('XÚC XẮC','Xúc xắc dẫn đầu. Hoàn toàn là do may.','Xúc xắc đứng cuối. Hoàn toàn là do xui.','Xúc xắc thắng. Nó cũng không biết vì sao.'),
'giay':('CUỘN GIẤY','Cuộn giấy dẫn đầu. Có người đang cần gấp.','Cuộn giấy đứng cuối. Ai đó vẫn đang ngồi đợi.','Cuộn giấy thắng. Có người vừa được cứu.'),
'len':('CUỘN LEN','Cuộn len dẫn đầu. Con mèo đang đuổi phía sau.','Cuộn len đứng cuối. Nó đang tự làm rối mình.','Cuộn len thắng. Con mèo vẫn chưa bắt được nó.'),
'trang':('MẶT TRĂNG','Mặt trăng dẫn đầu. Tối nay chắc trời đen thui.','Mặt trăng đứng cuối. Nó quen làm ca đêm rồi.','Mặt trăng thắng. Giờ nó phải về đi làm.'),
'nap':('NẮP CHAI','Nắp chai dẫn đầu. Cái chai không theo kịp.','Nắp chai đứng cuối. Nó vẫn còn hơi choáng.','Nắp chai thắng. Chúc bạn may mắn lần sau.'),
'banhda':('BÁNH ĐA','Bánh đa dẫn đầu. Giòn nhưng có bản lĩnh.','Bánh đa đứng cuối. Nó sợ rơi là vỡ.','Bánh đa thắng. Chưa mẻ miếng nào.'),
'mangcut':('MĂNG CỤT','Măng cụt dẫn đầu. Đội mũ nên rất tự tin.','Măng cụt đứng cuối. Nó còn bận giữ cái mũ.','Măng cụt thắng. Cái mũ vẫn còn nguyên.'),
'thanhlong':('THANH LONG','Thanh long dẫn đầu. Nó tưởng nó là rồng thật.','Thanh long đứng cuối. Rồng mà cũng biết mệt.','Thanh long thắng. Rồng bay rồi.'),
'saurieng':('SẦU RIÊNG','Sầu riêng dẫn đầu. Không ai dám vượt.','Sầu riêng đứng cuối. Nó có một nỗi sầu riêng.','Sầu riêng thắng. Mời ra ngoài ăn mừng.'),
'dalanh':('ĐÁ LẠNH','Viên đá lạnh dẫn đầu. Vừa chạy vừa tan.','Viên đá lạnh đứng cuối. Nó lạnh nhạt với cuộc đời.','Viên đá lạnh thắng. Nhận giải xong là hết.'),
'ga':('GÀ CON','Gà con dẫn đầu. Mẹ nó chưa biết chuyện này.','Gà con đứng cuối. Nó vừa dừng lại để ngủ.','Gà con thắng. Nó đòi về với mẹ.'),
'canoc':('CÁ NÓC','Cá nóc dẫn đầu. Nó phồng lên vì tự hào.','Cá nóc đứng cuối. Nó đang phồng lên vì dỗi.','Cá nóc thắng. Nhớ là đừng ăn nó.'),
'oc':('CON ỐC','Con ốc dẫn đầu. Khoa học chưa giải thích được.','Con ốc đứng cuối. Đúng như dự đoán.','Con ốc thắng. Cuộc đời không có gì chắc chắn.'),
'bong':('QUẢ BÓNG','Quả bóng dẫn đầu. Vì nó quen bị đá rồi.','Quả bóng đứng cuối. Nó đang bị xì hơi.','Quả bóng thắng. Lần này không ai đá nó.'),
}
RACE=[l.split('|') for l in '''Bữa sáng của bạn đang bỏ trốn. Chọn một món đi.|bao xoi trung ran banhda
Mâm cỗ Tết đang lăn mất rồi. Cứu món nào trước?|chung hanh keo duahau xoi
Cuộc đua của những đứa không có chân. Chọn một đứa đi.|cam xu oc da dau
Năm loại quả. Không quả nào muốn bị ăn.|cam duahau mangcut thanhlong saurieng
Cả căn bếp đang bỏ trốn. Chọn một đứa đi.|toi hanh khoai cachua chanh
Những thứ hay thất lạc nhất trong nhà. Đoán xem đứa nào về nhất.|cucao tay xu nap xucxac
Đồ tròn với đồ vuông, đứa nào lăn nhanh hơn?|gach chung dalanh cam bong
Con ốc nói hôm nay nó sẽ thắng. Bạn tin không?|oc ga canoc trung len
Con gà với quả trứng, đứa nào có trước? Đua là biết.|trung ga ran xoi da
Mặt trăng hôm nay nghỉ làm để đi đua.|trang trungthu xu bong canoc
Có người đang đợi cuộn giấy này rất gấp.|giay bao toi len dau
Năm đứa trắng đua với nhau. Nhìn mãi không phân biệt được.|bao dau giay toi trung
Trong năm đứa này, ai cứng đầu nhất?|da dua gach banhda saurieng
Cuộc đua của những đứa mềm yếu. Chọn một đứa đi.|dau xoi bao len keo
Đứa nào thắng thì tối nay bạn ăn đứa đó.|khoai dau trung xoi duahau
Đứa bạn chọn mà thua, tối nay bạn rửa bát.|nap giay tay cucao da
Đoán đúng đứa về nhất, bạn sẽ được, không gì cả.|keo xu cam oc nap
Năm đứa này không hề biết là mình đang đua.|mangcut trang khoai cucao ga
Xem hết video này, bạn sẽ già thêm một phút.|trung cachua thanhlong xucxac dalanh
Viên đá lạnh phải về đích trước khi tan.|dalanh da canoc dua cam
Đây là cuộc đua nặng mùi nhất hôm nay.|chanh toi hanh saurieng cachua
Bánh nào lăn giỏi nhất Việt Nam?|bao ran chung trungthu banhda
Sếp hỏi bạn đang làm gì. Bạn đang xem cái này.|khoai tay gach xu giay
Hôm nay không có gì xảy ra. Ngoài cuộc đua này.|len oc nap dau mangcut
Đứa bạn chọn sẽ về cuối. Không tin thì thử đi.|saurieng keo bong ran hanh
Chọn bằng trực giác. Bạn có ba giây.|thanhlong xoi trang dua cucao
Con mèo đang đi tìm cuộn len này.|len ga canoc bong trung
Đây là trận đua mà không ai yêu cầu.|gach toi xucxac chanh banhda
Đây là lý do tối nay bạn ngủ muộn.|trang bao cachua oc da'''.split('\n')]
ELIM=[l.split('|') for l in '''Tám đứa trong một cái vòng. Chỉ một đứa được ở lại.|da trung bao cachua chanh cam oc xu
Cái vòng này có một lỗ hổng. Giống kế hoạch của bạn.|tay gach xucxac nap cucao xu len giay
Đứa cuối cùng ở lại sẽ thắng. Thắng cái gì thì chưa biết.|duahau dua cam chanh mangcut thanhlong saurieng cachua
Chọn một đứa đi. Rồi nhìn nó rơi.|ga canoc oc trung len bong keo da
Căn phòng này đang mời từng đứa ra ngoài.|toi hanh khoai cachua dau xoi chanh trung
Đứa nào rơi đầu tiên thì phải rửa bát.|nap giay cucao tay xu da gach dalanh
Tám đứa rủ nhau đi chơi. Cuối cùng còn một đứa.|bao ran chung trungthu banhda xoi keo dau
Họp lớp kiểu gì mà cứ về dần thế này.|khoai oc ga cam trang bong mangcut toi
Đây là nhóm chat của bạn sau mười hai giờ đêm.|trang len ga bao cachua xucxac dua canoc
Đứa nào trụ lại lâu nhất, đứa đó vô tri nhất.|da khoai gach oc dau nap dua trung
Tiền lương của bạn trong tháng này, minh họa.|xu keo giay xucxac cucao bao nap tay
Quyết tâm dậy sớm của bạn, minh họa.|trang ga trung cam cachua len dalanh oc
Số người rủ được đi cà phê, minh họa.|cucao canoc hanh toi dua ran bong chanh
Cái vòng quay. Cái lỗ cũng quay. Đầu mình cũng quay.|keo thanhlong duahau cam trang xu bong len
Đoán xem trong này đứa nào lì nhất.|da saurieng gach dua oc chung banhda xucxac
Trò này không cần kỹ năng gì cả. Chọn đi.|mangcut tay dau bong toi ran ga nap
Đồ ăn trong tủ lạnh lúc nửa đêm, minh họa.|xoi bao dau trung cachua chanh dalanh keo
Đây là lối vào. Còn kia là lối ra.|thanhlong canoc khoai xu hanh trungthu giay da
Đứa bạn thích sẽ rơi trước. Cuộc đời là vậy.|ga trang keo bao oc mangcut cam cucao
Im lặng và nhìn cái vòng này đi.|len dua xucxac gach duahau chung toi bong'''.split('\n')]
# câu hỏi | nhân vật | 5 ô | ô kết quả | câu chốt
PLIN=[l.split('|') for l in '''Tối nay ăn gì? Để quả trứng quyết định.|trung|BÚN;CƠM;PHỞ;NHỊN;MÌ GÓI|4|Mì gói. Cũng không bất ngờ lắm.
Cuối tuần này làm gì? Để cục đá quyết định.|da|NGỦ;DỌN NHÀ;ĐI CHƠI;NGỦ TIẾP;NGỦ NỮA|3|Ngủ tiếp. Cục đá hiểu bạn thật.
Có nên nhắn tin cho người yêu cũ không?|chanh|KHÔNG;ĐỪNG;NGỦ ĐI;THÔI;KHÔNG|2|Ngủ đi. Quả chanh nói đúng đấy.
Bao giờ thì mình giàu? Hỏi đồng xu xem.|xu|MAI;SANG NĂM;KIẾP SAU;HỎI LẠI SAU;GIÀU RỒI|3|Hỏi lại sau. Đồng xu cũng đang nghèo.
Sáng mai có dậy sớm không?|ga|5 GIỜ;BÁO LẠI 5 PHÚT;6 GIỜ;KHÔNG;7 GIỜ|1|Báo lại năm phút. Nghe quen quá.
Hôm nay ai là người rửa bát?|nap|BẠN;CON MÈO;VẪN LÀ BẠN;ĐỂ MAI;AI KHÁC|2|Vẫn là bạn. Không cãi được đâu.
Có nên mua món đồ trong giỏ hàng không?|cucao|MUA;KHÔNG;ĐỢI GIẢM GIÁ;HẾT TIỀN;MUA HAI CÁI|4|Mua hai cái. Đừng nghe lời nó.
Người đó có thích bạn không?|keo|CÓ;KHÔNG;AI CƠ?;ĐANG BẬN;TRONG MƠ|2|Ai cơ? Đau nhất là câu này.
Kiếp trước bạn là cái gì?|gach|VUA;CÁI QUẠT;CON MÈO;CỤC GẠCH;LÁ RAU|1|Cái quạt. Hèn gì đầu bạn cứ quay quay.
Con vật nào đang điều khiển cuộc đời bạn?|canoc|MÈO;LƯỜI;GÀ;CÁ VÀNG;RÙA|3|Cá vàng. Bạn vừa quên câu hỏi là gì.
Bao giờ thì bắt đầu tập thể dục?|khoai|MAI;MỐT;THỨ HAI;SANG NĂM;THÔI|2|Thứ hai. Không nói rõ là thứ hai nào.
Siêu năng lực của bạn là gì?|thanhlong|BAY;TÀNG HÌNH;NGỦ MỌI NƠI;QUÊN CHÌA KHÓA;ĂN NHANH|3|Quên chìa khóa. Cái này bạn có sẵn rồi.
Vì sao hôm nay bạn mệt?|trang|THIẾU NGỦ;THỪA NGỦ;SINH RA ĐÃ VẬY;THỨ HAI;KHÔNG RÕ|2|Sinh ra đã vậy. Thế thì hết cách.
Nghề nào hợp với bạn nhất?|xucxac|GIÁM ĐỐC;NGẮM TRẦN NHÀ;THỬ GỐI;CA SĨ PHÒNG TẮM;NGỦ THUÊ|1|Ngắm trần nhà. Bạn có mười năm kinh nghiệm.
Món đồ bạn làm mất đang ở đâu?|tay|GẦM GIƯỜNG;TRONG TÚI;TỦ LẠNH;MẸ BIẾT;TAY KIA|3|Mẹ biết. Lúc nào mẹ cũng biết.
Hôm nay có nên gội đầu không?|dua|CÓ;MAI;BUỘC LÊN;ĐỘI MŨ;ĐỢI MƯA|3|Đội mũ. Một giải pháp thông minh.
Quên trả lời tin nhắn, giờ nói sao?|len|VỪA THẤY;HẾT PIN;ĐANG TẮM;THẢ TIM;Ừ|2|Đang tắm. Tắm từ thứ ba tuần trước.
Tương lai của bạn có gì?|cam|NHÀ;BÁT CHƯA RỬA;XE;CON MÈO;MẠNG KHỎE|1|Bát chưa rửa. Tương lai này rất gần.
Người ngoài hành tinh muốn gì ở bạn?|oc|MẬT KHẨU;BÁNH MÌ;MƯỢN SẠC;BẮT CÓC;KHÔNG GÌ|2|Mượn sạc. Ở đâu cũng vậy thôi.
Video này có ích gì không?|bao|KHÔNG;KHÔNG HẲN;CÓ (NHẦM);KHÔNG LUÔN;KHÔNG|2|Có, nhưng bị nhầm. Chân thành cảm ơn.'''.split('\n')]
ESC=[l.split('|') for l in '''Con ốc muốn về nhà. Nó phải qua sáu cái vòng.|oc
Bánh bao đang tìm cách thoát khỏi nồi hấp.|bao
Quả trứng đang đi tìm lối ra.|trung
Gà con lạc mẹ. Mẹ nó đang ở ngoài kia.|ga
Đồng xu này đang tìm đường rời khỏi ví bạn.|xu
Có người đang gọi cuộn giấy. Nhưng nó bị kẹt.|giay
Cà chua rất tức vì bị nhốt.|cachua
Mặt trăng bị kẹt trong một vòng lặp.|trang
Cá nóc bị kẹt. Vì nó phồng to quá.|canoc
Cục đá không muốn ra. Nhưng vẫn phải ra.|da
Viên kẹo đang trốn bọn trẻ con.|keo
Bánh chưng muốn ra khỏi tủ lạnh sau Tết.|chung
Cục tẩy bị nhốt vì tội xóa nhầm.|tay
Khoai tây muốn thoát kiếp khoai chiên.|khoai
Viên đá lạnh phải thoát ra trước khi tan.|dalanh'''.split('\n')]
MUL=[l.split('|') for l in '''Một cái bánh bao. Mỗi lần chạm vòng là thêm một cái.|bao
Ước gì tiền của bạn cũng như thế này.|xu
Một con gà con. Chờ một chút nhé.|ga
Từ hôm nay nhà bạn không bao giờ hết giấy.|giay
Một củ khoai tây. Chuyện sắp trở nên rất khoai.|khoai
Con ốc này đẻ hơi nhanh.|oc
Một quả cà chua đang giận. Rồi hai quả.|cachua
Bạn nói chỉ ăn một cái bánh rán thôi.|ran
Một con cá nóc. Rồi không còn là một nữa.|canoc
Bạn làm rơi một cái cúc áo. Chuyện là thế này.|cucao
Mỗi lần va vào vòng, quả trứng nhớ ra một quả nữa.|trung
Một quả măng cụt. Mua một, tặng rất nhiều.|mangcut'''.split('\n')]
GROW=[l.split('|') for l in '''Mỗi lần va vào tường, cá nóc lại to thêm.|canoc
Dưa hấu lớn nhanh hơn việc của bạn.|duahau
Cái bánh bao này nở hơi quá đà.|bao
Mặt trăng càng nhìn càng to. Nhìn đi.|trang
Khoai tây đang lớn. Không ai ngăn nó cả.|khoai
Bánh rán đang phồng lên từng chút một.|ran
Viên kẹo này không vừa miệng nữa rồi.|keo
Cục đá cũng biết lớn. Chỉ là rất từ từ.|da
Củ tỏi đang to dần. Mùi cũng vậy.|toi
Quả dừa này lớn lên mà không cần tưới.|dua
Quả cam này không biết điểm dừng.|cam'''.split('\n')]
POUR=[l.split('|') for l in '''Đoán xem cái lọ này chứa được bao nhiêu quả trứng.|trung|40
Bao nhiêu cái bánh bao thì đầy cái lọ này?|bao|46
Đoán xem có bao nhiêu đồng xu. Đúng cũng không được lấy.|xu|30
Bao nhiêu con ốc thì đầy một cái lọ?|oc|42
Lọ này đựng được bao nhiêu viên kẹo?|keo|28
Bao nhiêu quả cà chua giận dữ trong một cái lọ?|cachua|44
Đoán số cúc áo. Người đoán trước là người dũng cảm.|cucao|26
Bao nhiêu quả chanh thì đời đủ chua?|chanh|38
Bạn nghĩ lọ này chứa được bao nhiêu gà con?|ga|40
Đoán xem bao nhiêu cái nắp chai. Không ai kiểm tra đâu.|nap|32
Bao nhiêu cục đá thì cái lọ biết mệt?|da|48
Bao nhiêu viên xúc xắc? Đoán bừa cũng được.|xucxac|34'''.split('\n')]
P=dict(
start=['Không có giải thưởng gì đâu. Lăn!','Trọng tài ngủ rồi. Lăn!','Luật chơi là không có luật. Lăn!','Không ai chuẩn bị gì cả. Lăn!','Đếm đến ba cho có lệ. Lăn!'],
mid=['Bạn vẫn còn xem à? Tốt lắm.','Đoạn này không có gì. Nhưng đừng lướt.','Bạn có thể lướt đi. Nhưng bạn không làm thế.','Mình cũng không biết vì sao mình làm video này.','Nếu ai hỏi, cứ nói bạn đang học vật lý.','Hồi hộp chưa? Mình thì chưa.','Chuyên gia nhận định, đây là một vụ lăn.','Đời cũng vậy, cứ lăn rồi sẽ tới.','Bạn quên chớp mắt rồi kìa.','Thời gian này bạn sẽ không lấy lại được đâu.','Nước ngoài bếp chắc sôi rồi đấy.','Tập trung nào. Dù không để làm gì.'],
over=['Khoan. Có biến rồi.','Ủa, đứa nào vừa vượt lên kìa.','Một cú lật kèo không ai xin.','Khoan đã. Nhìn kìa.'],
end=['Bạn chọn đứa nào? Thua thì mai phục thù.','Đoán đúng thì tự vỗ tay nhé.','Đứa bạn chọn về thứ mấy? Khai thật đi.','Xong rồi đấy. Bạn quay lại với cuộc đời đi.','Cảm ơn bạn đã phí thời gian cùng mình.','Lát nữa lại có trận mới. Cũng vô nghĩa y như vậy.','Lưu lại đi. Sau này khỏi biết vì sao mình lưu.'],
elim=['Một đứa đã ra đi. Không ai để ý.','Lại một đứa nữa. Đi không chào câu nào.','Thêm một đứa nữa. Tạm biệt nhé.','Rơi rồi. Nhẹ như chưa từng tồn tại.','Nó ra ngoài mua nước. Chắc không về nữa.','Một đứa nữa bỏ cuộc chơi.'],
two=['Chỉ còn hai đứa. Nín thở đi.','Còn đúng hai đứa. Tự nhiên thấy căng.','Hai đứa cuối cùng. Bạn chọn ai?'],
endel=['Đứa bạn chọn rơi lúc nào? Khai thật đi.','Đoán đúng thì tự vỗ tay nhé.','Cảm ơn bạn đã phí thời gian cùng mình.','Xong rồi đấy. Bạn quay lại với cuộc đời đi.','Bạn chọn đứa nào? Thua thì mai phục thù.'],
plm=['Nó đang suy nghĩ. Bằng cách va đập.','Đây là cách ra quyết định khoa học nhất.','Đừng nín thở. Chỉ là một thứ đang rơi thôi.','Chuẩn bị tinh thần chấp nhận đi.'],
redo=['Lần này không tính. Thả lại.','Đấy mới là nháp. Làm lại nhé.','Kết quả này không vui. Thả lại.','Coi như chưa thấy gì. Lại nào.'],
endpl=['Kết quả này không được khiếu nại.','Không thích thì xem lại từ đầu.','Bạn có dám làm theo không?','Có gì thì đừng trách mình nhé.'],
esc=['Nó đập đầu rất nhiệt tình.','Lối ra ở ngay kia. Nó không thấy.','Qua được một vòng rồi. Còn nhiều lắm.','Sắp được rồi. Hoặc là không.','Kiên trì là tốt. Có mắt thì tốt hơn.','Bạn cũng đang nghiêng đầu theo đúng không?'],
last=['Còn đúng một vòng nữa thôi.','Vòng cuối rồi. Đừng lướt lúc này.','Chỉ còn một vòng. Cố lên.'],
out=['Thoát rồi. Giờ nó không biết đi đâu.','Tự do rồi. Ngoài này chẳng có gì.','Ra được rồi. Nó lại muốn quay vào.','Thoát rồi. Bạn cũng thở được rồi đấy.'],
endes=['Bạn vừa xem hết thật à? Đáng nể đấy.','Cảm ơn bạn đã phí thời gian cùng mình.','Bạn đoán nó mất bao nhiêu giây?','Nếu là bạn, bạn có tìm được lối ra không?'],
mul=['Bắt đầu hơi đông rồi.','Có vẻ đây là một sai lầm.','Không ai kiểm soát được nữa.','Dừng lại đi. Nó không dừng được.','Mình bắt đầu thấy lo rồi đấy.','Đông thế này thì ai trả tiền nhà?'],
full=['Đầy rồi. Không nhúc nhích được nữa.','Chật kín rồi. Giống xe buýt giờ tan tầm.','Hết chỗ rồi. Ai vào sau thì đứng.'],
endmu=['Bạn đoán trước được con số này không?','Để thêm một phút nữa chắc tràn ra ngoài.','Cảm ơn bạn đã phí thời gian cùng mình.','Bình luận con số bạn đoán đi.'],
gro=['Nó to hơn rồi. Bạn có thấy không?','Căn phòng bắt đầu chật.','Nó không hiểu sao mọi thứ cứ nhỏ lại.','Càng to thì càng va. Càng va thì càng to.','Bạn đang chờ nó vừa khít đúng không?'],
fit=['Vừa khít. Thỏa mãn chưa?','Hết chỗ rồi. Giống tủ quần áo của bạn.','Kín mít. Giờ nó ở đó luôn.'],
endgr=['Bạn vừa xem hết thật à? Đáng nể đấy.','Xong rồi đấy. Bạn quay lại với cuộc đời đi.','Xem lại lần nữa cũng vẫn vừa khít thôi.','Cảm ơn bạn đã phí thời gian cùng mình.'],
pou=['Bạn đoán chưa? Đoán đi, không mất tiền.','Vẫn còn chỗ. Hình như thế.','Người thông minh đang đếm. Người khôn thì chờ.','Đoán xong rồi thì đừng đổi nhé.','Tiếng này nghe cũng dễ ngủ đấy.'],
ans=['Đáp án đây. Bạn lệch bao nhiêu?','Con số là đây. Bạn đoán gần không?','Đây nhé. Đúng một nửa cũng tính là giỏi.'],
endpo=['Đoán sai cũng không sao. Không ai biết đâu.','Bình luận con số bạn đoán đi.','Đoán đúng thì tự vỗ tay nhé.','Giờ thì ai nhặt lại đây?'])
def lines():
    s=[]
    for R in(ELIM,PLIN,RACE,ESC,MUL,GROW,POUR):s+=[r[0] for r in R]
    s+=[r[4] for r in PLIN]
    for v in P.values():s+=v
    for c in C.values():s+=c[1:]
    return list(dict.fromkeys(s))
if __name__=='__main__':
    print(len(C),len(RACE),len(ELIM),len(PLIN),len(ESC),len(MUL),len(GROW),len(POUR),sum(map(len,(RACE,ELIM,PLIN,ESC,MUL,GROW,POUR))),len(lines()))
    for R in(RACE,ELIM):
        for r in R:
            for c in r[1].split():assert c in C,c
    open('lines.txt','w').write('\n'.join(lines()))
