print('Hệ thống tính tiền tự động')
while True:
    try: 
        total_price = int(input('Nhập tổng tiền hóa đơn ban đầu: '));
        if total_price > 0 and total_price < 500000:
            print('Không được giảm giá')
        elif total_price > 500000:
            total_discount = total_price * 0.1
            total_after = total_price - total_discount
            break
        else:
            print('Số tiền không hợp lệ, vui lòng nhập lại')
    except:
        print('Lỗi, không hợp lệ')
print(f'Số tiền được giảm giá là {total_discount} VND')
print(f'Tổng tiền khách phải trả là {total_after} VND')