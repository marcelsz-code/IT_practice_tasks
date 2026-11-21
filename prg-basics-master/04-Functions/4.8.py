def time_string(hours, minutes, time_format):
    if time_format == '24':
        return f"{hours:02}:{minutes:02}" # :02 gwarantuje wyświetlenie liczby na dwóch miejscach

    elif time_format == '12':
        period = 'am' if hours < 12 else 'pm' # Określenie pory dnia (am dla godzin 0-11, pm dla 12-23)

        hour_12 = hours % 12 # Przeliczenie godziny na system 12-godzinny
        if hour_12 == 0:
            hour_12 = 12

        return f"{hour_12}:{minutes:02}{period}"



print(f"time_string(15, 38, '24') -> '{time_string(15, 38, '24')}'")
print(f"time_string(8, 3, '24')   -> '{time_string(8, 3, '24')}'")
print(f"time_string(0, 5, '24')   -> '{time_string(0, 5, '24')}'")
print(f"time_string(11, 15, '12') -> '{time_string(11, 15, '12')}'")
print(f"time_string(0, 7, '12')   -> '{time_string(0, 7, '12')}'")
print(f"time_string(7, 30, '12')  -> '{time_string(7, 30, '12')}'")
print(f"time_string(12, 46, '12') -> '{time_string(12, 46, '12')}'")
print(f"time_string(13, 10, '12') -> '{time_string(13, 10, '12')}'")
print(f"time_string(19, 2, '12')  -> '{time_string(19, 2, '12')}'")
