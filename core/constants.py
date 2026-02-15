
"""System-wide constants for RESCUE platform."""

# User Types
USER_TYPE_CLIENT = 'client'
USER_TYPE_MOTORCYCLE_RIDER = 'motorcycle_rider'
USER_TYPE_CAR_DRIVER = 'car_driver'
USER_TYPE_TOW_OPERATOR = 'tow_operator'
USER_TYPE_PERSONAL_DRIVER = 'personal_driver'
USER_TYPE_ADMIN = 'admin'

USER_TYPES = (
    (USER_TYPE_CLIENT, 'Client'),
    (USER_TYPE_MOTORCYCLE_RIDER, 'Motorcycle Rider'),
    (USER_TYPE_CAR_DRIVER, 'Car Driver'),
    (USER_TYPE_TOW_OPERATOR, 'Tow Operator'),
    (USER_TYPE_PERSONAL_DRIVER, 'Personal Driver'),
    (USER_TYPE_ADMIN, 'Admin'),
)

# Admin Levels
ADMIN_LEVEL_SUPER = 'super_admin'
ADMIN_LEVEL_OPERATIONS = 'operations_manager'
ADMIN_LEVEL_SUPPORT = 'support_staff'

ADMIN_LEVELS = (
    (ADMIN_LEVEL_SUPER, 'Super Admin'),
    (ADMIN_LEVEL_OPERATIONS, 'Operations Manager'),
    (ADMIN_LEVEL_SUPPORT, 'Support Staff'),
)

# Service Status
STATUS_REQUESTED = 'requested'
STATUS_MATCHED = 'matched'
STATUS_ACCEPTED = 'accepted'
STATUS_IN_PROGRESS = 'in_progress'
STATUS_COMPLETED = 'completed'
STATUS_CANCELLED = 'cancelled'

# Jam Rescue Specific Statuses
JAM_STATUS_RIDER_ARRIVED = 'rider_arrived'
JAM_STATUS_VEHICLE_DELIVERED = 'vehicle_delivered'

# Breakdown Specific Statuses
BREAKDOWN_STATUS_EN_ROUTE = 'en_route'
BREAKDOWN_STATUS_ARRIVED = 'arrived'
BREAKDOWN_STATUS_LOADING = 'loading'
BREAKDOWN_STATUS_IN_TRANSIT = 'in_transit'
BREAKDOWN_STATUS_DELIVERED = 'delivered'

# Payment Methods
PAYMENT_CASH = 'cash'
PAYMENT_MTN = 'mtn_mobile_money'
PAYMENT_AIRTEL = 'airtel_mobile_money'
PAYMENT_CARD = 'card'

PAYMENT_METHODS = (
    (PAYMENT_CASH, 'Cash'),
    (PAYMENT_MTN, 'MTN Mobile Money'),
    (PAYMENT_AIRTEL, 'Airtel Money'),
    (PAYMENT_CARD, 'Card'),
)

# Payment Status
PAYMENT_PENDING = 'pending'
PAYMENT_COMPLETED = 'completed'
PAYMENT_FAILED = 'failed'

PAYMENT_STATUSES = (
    (PAYMENT_PENDING, 'Pending'),
    (PAYMENT_COMPLETED, 'Completed'),
    (PAYMENT_FAILED, 'Failed'),
)

# Vehicle Types for Breakdown
VEHICLE_SMALL_CAR = 'small_car'
VEHICLE_SUV = 'suv'
VEHICLE_VAN = 'van'
VEHICLE_TRUCK = 'truck'

VEHICLE_TYPES = (
    (VEHICLE_SMALL_CAR, 'Small Car'),
    (VEHICLE_SUV, 'SUV'),
    (VEHICLE_VAN, 'Van'),
    (VEHICLE_TRUCK, 'Truck'),
)

# Recovery Methods
RECOVERY_TOW = 'tow_truck'
RECOVERY_FLATBED = 'flatbed'

RECOVERY_METHODS = (
    (RECOVERY_TOW, 'Tow Truck'),
    (RECOVERY_FLATBED, 'Flatbed'),
)

# License Classes
LICENSE_A = 'A'
LICENSE_A1 = 'A1'
LICENSE_B = 'B'
LICENSE_B1 = 'B1'
LICENSE_BE = 'BE'
LICENSE_C = 'C'
LICENSE_C1 = 'C1'
LICENSE_CE = 'CE'
LICENSE_D = 'D'
LICENSE_DE = 'DE'

LICENSE_CLASSES = (
    (LICENSE_A, 'Class A - Heavy Motorcycles'),
    (LICENSE_A1, 'Class A1 - Light Motorcycles'),
    (LICENSE_B, 'Class B - Light Vehicles'),
    (LICENSE_B1, 'Class B1 - Three-wheelers'),
    (LICENSE_BE, 'Class BE - Light Vehicle + Trailer'),
    (LICENSE_C, 'Class C - Medium Vehicles'),
    (LICENSE_C1, 'Class C1 - Light Trucks'),
    (LICENSE_CE, 'Class CE - Heavy Vehicle + Trailer'),
    (LICENSE_D, 'Class D - Passenger Vehicles'),
    (LICENSE_DE, 'Class DE - Passenger + Trailer'),
)

# Verification Status
VERIFICATION_PENDING = 'pending'
VERIFICATION_APPROVED = 'approved'
VERIFICATION_REJECTED = 'rejected'

VERIFICATION_STATUSES = (
    (VERIFICATION_PENDING, 'Pending'),
    (VERIFICATION_APPROVED, 'Approved'),
    (VERIFICATION_REJECTED, 'Rejected'),
)

# Contract Duration Types
DURATION_DAILY = 'daily'
DURATION_WEEKLY = 'weekly'
DURATION_MONTHLY = 'monthly'

DURATION_TYPES = (
    (DURATION_DAILY, 'Daily'),
    (DURATION_WEEKLY, 'Weekly'),
    (DURATION_MONTHLY, 'Monthly'),
)

# Notification Types
NOTIFICATION_SERVICE_UPDATE = 'service_update'
NOTIFICATION_PAYMENT = 'payment'
NOTIFICATION_RATING_REMINDER = 'rating_reminder'
NOTIFICATION_SYSTEM = 'system'
NOTIFICATION_PROMOTIONAL = 'promotional'

NOTIFICATION_TYPES = (
    (NOTIFICATION_SERVICE_UPDATE, 'Service Update'),
    (NOTIFICATION_PAYMENT, 'Payment'),
    (NOTIFICATION_RATING_REMINDER, 'Rating Reminder'),
    (NOTIFICATION_SYSTEM, 'System'),
    (NOTIFICATION_PROMOTIONAL, 'Promotional'),
)

# Default Pricing (These will be stored in SystemSettings)
DEFAULT_JAM_RESCUE_BASE_FEE = 15000
DEFAULT_JAM_RESCUE_PER_KM = 2500
DEFAULT_PEAK_HOUR_SURCHARGE = 0.20
DEFAULT_NIGHT_SURCHARGE = 0.30
DEFAULT_RAIN_SURCHARGE = 0.15

# Breakdown Pricing Defaults
DEFAULT_BREAKDOWN_SMALL_CAR_BASE = 50000
DEFAULT_BREAKDOWN_SUV_BASE = 70000
DEFAULT_BREAKDOWN_VAN_BASE = 90000
DEFAULT_BREAKDOWN_TRUCK_BASE = 120000
DEFAULT_BREAKDOWN_SMALL_CAR_PER_KM = 3000
DEFAULT_BREAKDOWN_SUV_PER_KM = 3000
DEFAULT_BREAKDOWN_VAN_PER_KM = 4000
DEFAULT_BREAKDOWN_TRUCK_PER_KM = 5000
DEFAULT_BREAKDOWN_DEPOSIT = 30000

# Personal Driver Pricing Defaults
DEFAULT_DRIVER_DAILY_RATE = 80000
DEFAULT_DRIVER_WEEKLY_RATE = 420000
DEFAULT_DRIVER_MONTHLY_RATE = 920000
DEFAULT_DRIVER_MONTHLY_SALARY = 800000
DEFAULT_DRIVER_OVERTIME_RATE = 15000

# Commission Rates Defaults
DEFAULT_JAM_RESCUE_COMMISSION = 0.10
DEFAULT_BREAKDOWN_COMMISSION = 0.15
DEFAULT_PERSONAL_DRIVER_COMMISSION = 0.15

# Jam Rescue Provider Split (after commission)
DEFAULT_RIDER_SPLIT = 0.60
DEFAULT_CAR_DRIVER_SPLIT = 0.30

# System Limits
MAX_SEARCH_RADIUS_KM = 5
MAX_PROVIDER_OPTIONS = 3
AUTO_ASSIGN_TIMEOUT_SECONDS = 120
MIN_RATING_THRESHOLD = 3.0

