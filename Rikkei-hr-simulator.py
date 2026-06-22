from abc import ABC, abstractmethod


class BaseEmployee(ABC):


    company_name = "Rikkei Education"
    base_salary_rate = 3_000_000

    def __init__(self, emp_code: str, full_name: str):
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def working_hours(self) -> int:

        return self.__working_hours

    def _add_working_hours(self, hours: int):

        if hours <= 0:
            raise ValueError("Số giờ cập nhật không được nhỏ hơn hoặc bằng 0.")
        self.__working_hours += hours

    @property
    def full_name(self) -> str:
        return self.__full_name

    @full_name.setter
    def full_name(self, value: str):

        self.__full_name = " ".join(value.strip().split()).upper()

    @abstractmethod
    def calculate_salary(self) -> float:

        pass

    @abstractmethod
    def update_kpi(self, progress):

        pass

    def __add__(self, other):

        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other) -> bool:

        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code: str) -> bool:

        return len(emp_code) == 10 and emp_code.startswith("RKE")

    @classmethod
    def update_base_salary_rate(cls, new_rate: float):

        if new_rate <= 0:
            raise ValueError("Mức lương cơ sở phải lớn hơn 0.")
        cls.base_salary_rate = new_rate

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.emp_code} - {self.full_name})"



class Lecturer(BaseEmployee):


    SLOT_BONUS = 500_000

    def __init__(self, emp_code: str, full_name: str):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.kpi_progress = "0%"

    def calculate_salary(self) -> float:

        base = self.working_hours * self.base_salary_rate
        bonus = self.teaching_slots * self.SLOT_BONUS
        return base + bonus

    def update_kpi(self, progress):

        self.kpi_progress = progress
        print(f"  Cập nhật KPI thành công! Tiến độ chương trình: {progress}.")

    def conduct_class(self):

        self.teaching_slots += 1
        self._add_working_hours(2)



class AdmissionStaff(BaseEmployee):


    COMMISSION_RATE = 0.05

    def __init__(self, emp_code: str, full_name: str):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100_000_000

    def calculate_salary(self) -> float:

        base = self.working_hours * self.base_salary_rate
        commission = self.revenue_generated * self.COMMISSION_RATE
        return base + commission

    def update_kpi(self, progress):

        amount = float(progress)
        if amount <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += amount
        print(f"  Cập nhật KPI thành công!")
        print(f"  Doanh số tích lũy mới: {self.revenue_generated:,.0f} VND.")



class HybridManager(Lecturer, AdmissionStaff):


    def __init__(self, emp_code: str, full_name: str):
        Lecturer.__init__(self, emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100_000_000

    def calculate_salary(self) -> float:

        base = self.working_hours * self.base_salary_rate
        teaching_bonus = self.teaching_slots * self.SLOT_BONUS
        commission = self.revenue_generated * self.COMMISSION_RATE
        return base + teaching_bonus + commission

    def update_kpi(self, progress):

        amount = float(progress)
        if amount <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += amount
        print(f"  Cập nhật KPI thành công!")
        print(f"  Doanh số tích lũy mới: {self.revenue_generated:,.0f} VND.")



class VietcombankCorporateService:


    def transfer_salary(self, employee: BaseEmployee, amount: float):

        print(f"  [Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"  Xác thực đối tác bằng Duck Typing thành công!")
        print(f"  Ngân hàng đối tác đã giải ngân thành công số tiền: "
              f"{amount:,.0f} VND tới nhân sự {employee.emp_code}.")


class TechcombankCorporateService:


    def transfer_salary(self, employee: BaseEmployee, amount: float):

        print(f"  [Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"  Xác thực đối tác bằng Duck Typing thành công!")
        print(f"  Ngân hàng đối tác đã giải ngân thành công số tiền: "
              f"{amount:,.0f} VND tới nhân sự {employee.emp_code}.")


def execute_payroll(payment_service, employee: BaseEmployee, amount: float):

    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print("  [LỖI] Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ "
              "hoặc chưa được liên kết liên thông kỹ thuật.")



def print_separator():
    print("=" * 46)


def print_menu():
    print_separator()
    print("  RIKKEI EDUCATION HR SIMULATOR PRO")
    print_separator()
    print("  1. Tuyển dụng nhân sự mới")
    print("  2. Xem thông tin & Kiểm tra MRO")
    print("  3. Ghi nhận công nhật & Cập nhật KPI")
    print("  4. Tổng hợp quỹ lương và ngân sách")
    print("  5. Kiểm tra gộp giờ & So sánh hiệu suất")
    print("  6. Giải ngân lương qua Cổng đối tác")
    print("  7. Thoát chương trình")
    print_separator()



def feature_recruit(employees: list):

    print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("  1. Lecturer       (Giảng viên chuyên trách)")
    print("  2. AdmissionStaff (Nhân viên Tuyển sinh)")
    print("  3. HybridManager  (Quản lý kiêm Giảng dạy)")

    match input("Chọn loại nhân sự (1-3): ").strip():
        case "1":
            role_label = "Giảng viên"
            role_class = Lecturer
        case "2":
            role_label = "Nhân viên Tuyển sinh"
            role_class = AdmissionStaff
        case "3":
            role_label = "Quản lý Hybrid"
            role_class = HybridManager
        case _:
            print("  [LỖI] Lựa chọn không hợp lệ.")
            return None

    emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
    if not BaseEmployee.validate_employee_code(emp_code):
        print("  [LỖI] Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        return None

    if any(e.emp_code == emp_code for e in employees):
        print("  [LỖI] Mã nhân sự đã tồn tại trong hệ thống.")
        return None

    raw_name = input("Nhập họ và tên: ")
    emp = role_class(emp_code, raw_name)
    employees.append(emp)
    print(f"\n  Tuyển dụng {role_label} thành công!")
    print(f"  Tên nhân sự : {emp.full_name}")
    print(f"  Mã nhân sự  : {emp.emp_code}")
    return emp



def feature_view_info(current_employee):

    if current_employee is None:
        print("  [LỖI] Chưa có nhân sự nào được chọn. Hãy tuyển dụng trước.")
        return

    emp = current_employee
    print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print(f"  Loại nhân sự : {emp.__class__.__name__}")
    print(f"  Tổ chức      : {emp.company_name}")
    print(f"  Mã nhân sự   : {emp.emp_code}")
    print(f"  Họ và tên    : {emp.full_name}")
    print(f"  Giờ làm việc : {emp.working_hours} giờ")

    if isinstance(emp, Lecturer):
        print(f"  Số ca dạy    : {emp.teaching_slots} ca")
    if isinstance(emp, AdmissionStaff):
        print(f"  Doanh số     : {emp.revenue_generated:,.0f} VND")

    print("\n--- DANH SÁCH MRO (Method Resolution Order) ---")
    for idx, cls in enumerate(type(emp).__mro__):
        print(f"  [{idx}] {cls}")



def feature_update_worklog(current_employee):

    if current_employee is None:
        print("  [LỖI] Chưa có nhân sự nào được chọn.")
        return

    emp = current_employee
    print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
    print("  1. Ghi nhận tham gia đứng lớp (Giảng viên / Hybrid)")
    print("  2. Cập nhật tiến độ KPI / Doanh số")

    match input("Chọn tác vụ (1-2): ").strip():
        case "1":
            if not isinstance(emp, Lecturer):
                print("  [LỖI] Nhân sự này không có chức năng đứng lớp.")
                return
            try:
                emp.conduct_class()
                print(f"  Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                print(f"  Số ca dạy hiện tại   : {emp.teaching_slots} ca.")
                print(f"  Giờ làm việc tích lũy: {emp.working_hours} giờ.")
            except ValueError as e:
                print(f"  [LỖI] {e}")

        case "2":
            raw = input("Nhập giá trị tiến độ / doanh số mới: ").strip()
            try:
                emp.update_kpi(raw)
            except ValueError as e:
                print(f"  [LỖI] {e}")

        case _:
            print("  [LỖI] Lựa chọn không hợp lệ.")



def feature_calculate_salary(current_employee):

    if current_employee is None:
        print("  [LỖI] Chưa có nhân sự nào được chọn.")
        return

    emp = current_employee
    salary = emp.calculate_salary()
    base_wage = emp.working_hours * emp.base_salary_rate

    print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
    print(f"  Nhân sự                : {emp.full_name} (Loại: {emp.__class__.__name__})")
    print(f"  Mức lương cơ sở        : {emp.base_salary_rate:,.0f} VND/giờ")
    print(f"  Số giờ làm việc        : {emp.working_hours} giờ")
    print(f"  Lương cứng (giờ × đơn) : {base_wage:,.0f} VND")

    bonus = salary - base_wage
    if isinstance(emp, HybridManager):
        label = "Phụ cấp ca dạy + Hoa hồng tuyển sinh"
    elif isinstance(emp, Lecturer):
        label = "Phụ cấp ca dạy"
    else:
        label = "Hoa hồng tuyển sinh (5%)"

    print(f"  {label:30s}: {bonus:,.0f} VND")
    print(f"  {'Tổng lương thực nhận':30s}: {salary:,.0f} VND")
    return salary



def feature_compare_hours(current_employee, employees: list):

    if current_employee is None:
        print("  [LỖI] Chưa có nhân sự nào được chọn.")
        return

    emp_a = current_employee
    others = [e for e in employees if e.emp_code != emp_a.emp_code]

    if not others:
        print("  [LỖI] Chưa có nhân sự thứ hai trong hệ thống để so sánh.")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
    print(f"  Nhân sự hiện tại (A): {emp_a.full_name} (Giờ công: {emp_a.working_hours} giờ)")
    print("\n  Danh sách nhân sự đối ứng (B):")
    for i, e in enumerate(others, 1):
        print(f"    {i}. {e.emp_code} — {e.full_name} ({e.working_hours} giờ)")

    try:
        choice = int(input("  Chọn nhân sự đối ứng (số thứ tự): ").strip())
        emp_b = others[choice - 1]
    except (ValueError, IndexError):
        print("  [LỖI] Lựa chọn không hợp lệ.")
        return

    try:
        total_hours = emp_a + emp_b
        is_less = emp_a < emp_b
    except TypeError:
        print("  [LỖI] Không thể thực hiện phép toán với kiểu dữ liệu không hợp lệ.")
        return

    comparison = "ÍT HƠN" if is_less else ("BẰNG" if emp_a.working_hours == emp_b.working_hours else "NHIỀU HƠN")
    print(f"\n  [Kết quả So sánh (__lt__)]: Giờ công của A {comparison} nhân sự B.")
    print(f"  [Kết quả Tổng hợp (__add__)]: Tổng giờ làm việc cả 2 nhân sự: {total_hours} giờ.")



def feature_payroll_gateway(current_employee):

    if current_employee is None:
        print("  [LỖI] Chưa có nhân sự nào được chọn.")
        return

    emp = current_employee
    print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
    print("  1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
    print("  2. Chi trả qua tài khoản Doanh nghiệp Techcombank")

    match input("  Chọn cổng ngân hàng (1-2): ").strip():
        case "1":
            gateway = VietcombankCorporateService()
        case "2":
            gateway = TechcombankCorporateService()
        case _:
            print("  [LỖI] Lựa chọn không hợp lệ.")
            return

    raw_amount = input("  Nhập số tiền giải ngân: ").strip()
    try:
        amount = float(raw_amount.replace(",", ""))
        if amount <= 0:
            raise ValueError("Số tiền phải lớn hơn 0.")
        execute_payroll(gateway, emp, amount)
    except ValueError as e:
        print(f"  [LỖI] Dữ liệu số tiền không hợp lệ: {e}")



def select_active_employee(employees: list):

    if not employees:
        print("  [LỖI] Danh sách nhân sự trống. Hãy tuyển dụng trước.")
        return None

    print("\n--- CHỌN NHÂN SỰ ĐANG ACTIVE ---")
    for i, e in enumerate(employees, 1):
        print(f"  {i}. {e.emp_code} — {e.full_name} ({e.__class__.__name__})")

    try:
        choice = int(input("  Nhập số thứ tự: ").strip())
        return employees[choice - 1]
    except (ValueError, IndexError):
        print("  [LỖI] Lựa chọn không hợp lệ.")
        return None



def main():
    employees = []
    current_employee = None

    while True:
        print_menu()

        if current_employee:
            print(f"  [Active] {current_employee.emp_code} — {current_employee.full_name}"
                  f" ({current_employee.__class__.__name__})")
            print()

        match input("Chọn chức năng (1-7): ").strip():
            case "1":
                new_emp = feature_recruit(employees)
                if new_emp:
                    current_employee = new_emp

            case "2":
                if employees:
                    switch = input("  Đổi nhân sự active? (y/N): ").strip().lower()
                    if switch == "y":
                        current_employee = select_active_employee(employees)
                feature_view_info(current_employee)

            case "3":
                if employees:
                    switch = input("  Đổi nhân sự active? (y/N): ").strip().lower()
                    if switch == "y":
                        current_employee = select_active_employee(employees)
                feature_update_worklog(current_employee)

            case "4":
                if employees:
                    switch = input("  Đổi nhân sự active? (y/N): ").strip().lower()
                    if switch == "y":
                        current_employee = select_active_employee(employees)
                feature_calculate_salary(current_employee)

            case "5":
                if employees:
                    switch = input("  Đổi nhân sự active? (y/N): ").strip().lower()
                    if switch == "y":
                        current_employee = select_active_employee(employees)
                feature_compare_hours(current_employee, employees)

            case "6":
                if employees:
                    switch = input("  Đổi nhân sự active? (y/N): ").strip().lower()
                    if switch == "y":
                        current_employee = select_active_employee(employees)
                feature_payroll_gateway(current_employee)

            case "7":
                print("\n  Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
                break

            case _:
                print("  [LỖI] Chức năng không tồn tại. Vui lòng chọn từ 1–7.")

        print()



if __name__ == "__main__":
    main()