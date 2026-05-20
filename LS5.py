while True:    
    print('=' * 50)
    print('      KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI')
    print('=' * 50, '\n')

    print('[Nhập thông tin nhân viên]')

    employee_id = input('1. Enter Employee ID: ')
    full_name = input('2. Enter Full Name: ')
    current_salary = int(input('3. Enter current Salary in VND (Number > 0): '))

    while current_salary <= 0:
        print('[!] LỖI: Lương không thể là sso âm hoặc bằng 0. Vui lòng nhập lại !')
        current_salary = int(input('3. Enter current Salary in VND (Number > 0): '))

    performance_score = float(input('4. Enter Performance Score (1.0 to 5.0): '))
    while performance_score < 1 or performance_score > 5:
        print('[!] LỖI: Điểm KPI pải nằm trong khoảng từ 1.0 đến 5.0 !')
        performance_score = float(input('4. Enter Performance Score (1.0 to 5.0): '))

    year_of_exp = int(input('Enter Year of Exp (Interger >= 0): '))
    while year_of_exp < 0:
        print('[!] LỖI: Năm kinh nghiệm phải là 1 số lớn hơn hoặc bằng 0 !')
        year_of_exp = int(input('Enter Year of Exp (Interger >= 0): '))


    print('=' * 50)
    print('            E-PROFILE CẬP NHẬT')
    print('=' * 50)
    print(f'- ID: {employee_id}')
    print(f'Name: {full_name}')
    print(f'Salary: {current_salary} VNĐ')
    print(f'KPI Score: {performance_score} / 5.0')
    print(f'Experience: {year_of_exp} years')

    print('=' * 50)
    print('           IT SYSTEM LOG')
    print('=' * 50)
    print(f'employee_id       | {type(employee_id)}')
    print(f'full_name         | {type(full_name)}')
    print(f'current_salary    | {type(current_salary)}')
    print(f'performance score | {type(performance_score)}')
    print(f'year_of_exp       | {type(year_of_exp)}')
    print('-' * 50)

    choice = input('Do you want to enter another employee ? (y/n): ')
    if choice == 'n':
        print('Đang tắt...... Tạm biệt!')
        break