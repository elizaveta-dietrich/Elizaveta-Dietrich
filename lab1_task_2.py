disk_size_mb = 1.44
pages = 100
lines_per_page = 50
characters_per_line = 25
bytes_per_character = 4

disk_size_bytes = int(disk_size_mb * 1024 * 1024)
book_size_bytes = pages * lines_per_page * characters_per_line * bytes_per_character
book_count = disk_size_bytes // book_size_bytes

print("Количество книг, помещающихся на дискету:", book_count)
