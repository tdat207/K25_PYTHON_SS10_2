playlist = []

while True:
    print("\n===== QUẢN LÝ DANH SÁCH PHÁT NHẠC =====")
    print("1. Thêm bài hát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát")
    print("4. Sắp xếp và Trích xuất")
    print("5. Thoát")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí bất kỳ")
            chon_phu = input("Chọn cách thêm (1-2): ")

            if chon_phu == "1":
                ten_bai = input("Nhập tên bài hát: ")
                playlist.append(ten_bai)
                print("Thêm thành công! Số lượng hiện tại:", len(playlist))
                
            elif chon_phu == "2":
                ten_bai = input("Nhập tên bài hát: ")
                vi_tri_nhap = input("Nhập vị trí muốn chèn (Bắt đầu từ 0): ")
                
                if vi_tri_nhap.isdigit() == True:
                    vi_tri = int(vi_tri_nhap)
                    if vi_tri >= 0 and vi_tri <= len(playlist):
                        playlist.insert(vi_tri, ten_bai)
                        print("Chèn thành công! Số lượng hiện tại:", len(playlist))
                    else:
                        print("Vị trí không hợp lệ.")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

        case "2":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("\n--- DANH SÁCH PHÁT ---")
                for i in range(len(playlist)):
                    print(str(i + 1) + ". " + playlist[i])

        case "3":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("1. Xóa theo tên bài hát")
                print("2. Xóa theo số thứ tự")
                chon_phu = input("Chọn cách xóa (1-2): ")

                if chon_phu == "1":
                    ten_bai = input("Nhập tên bài hát cần xóa: ")
                    
                    tim_thay = False
                    for bai in playlist:
                        if bai == ten_bai:
                            tim_thay = True
                            break
                            
                    if tim_thay == True:
                        playlist.remove(ten_bai)
                        print("Đã xóa bài hát", ten_bai, "khỏi danh sách.")
                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")
                        
                elif chon_phu == "2":
                    vi_tri_nhap = input("Nhập số thứ tự cần xóa (1, 2, 3...): ")
                    
                    if vi_tri_nhap.isdigit() == True:
                        vi_tri = int(vi_tri_nhap) - 1
                        if vi_tri >= 0 and vi_tri < len(playlist):
                            bai_xoa = playlist.pop(vi_tri)
                            print("Đã xóa bài hát", bai_xoa, "khỏi danh sách.")
                        else:
                            print("Vị trí không hợp lệ.")
                    else:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

        case "4":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("1. Sắp xếp danh sách (A-Z)")
                print("2. Nghe thử 3 bài đầu tiên")
                chon_phu = input("Chọn chức năng (1-2): ")

                if chon_phu == "1":
                    playlist.sort()
                    print("Đã sắp xếp danh sách theo bảng chữ cái!")
                elif chon_phu == "2":
                    print("3 bài hát đầu tiên:")
                    dem = 0
                    for bai in playlist:
                        print(str(dem + 1) + ". " + bai)
                        dem = dem + 1
                        if dem == 3:
                            break
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")