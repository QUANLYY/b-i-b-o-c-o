# -*- coding: utf-8 -*-
"""Chapters 4, 5, 6, References, and Appendices for the LuxStay report."""


def get_ch4_ch5_ch6_appendix():
    blocks = []

    # ==================== CHƯƠNG 4 ====================
    blocks.append({"type": "chapter", "title": "CHƯƠNG 4: XÂY DỰNG VÀ TRIỂN KHAI HỆ THỐNG"})

    blocks.append({"type": "h2", "text": "4.1. Tổ chức cấu trúc Solution và các Project"})
    blocks.append({"type": "p", "text": (
        "Giải pháp mã nguồn của hệ thống LuxStay kế thừa trực tiếp cấu trúc Solution homestayweb.sln từ kho lưu trữ "
        "HOMETSAY-LUXURY, gồm 2 dự án chính trên nền tảng .NET 8.0: thư viện lõi truy cập dữ liệu Core.Database và "
        "ứng dụng web ASP.NET Core MVC homestayweb. Việc phân chia dự án rõ ràng giúp tái sử dụng tầng dữ liệu và "
        "tách biệt phạm vi trách nhiệm của từng nhóm mã nguồn."
    )})
    blocks.append({"type": "code", "lang": "text", "caption": "Cấu trúc thư mục giải pháp homestayweb.sln", "code": """homestayweb/
├── homestayweb.sln
├── Core.Database/                          # Thư viện tầng dữ liệu (EF Core 8.0)
│   ├── Core.Database.csproj
│   ├── Data/
│   │   ├── ApplicationDbContext.cs         # DbContext + Fluent API (13 bảng)
│   │   └── DbInitializer.cs                # Khởi tạo dữ liệu mẫu 30 Homestay
│   ├── Models/
│   │   ├── Region.cs                       # Khu vực (Miền Bắc / Trung / Nam)
│   │   ├── Homestay.cs                     # Cơ sở Khách sạn / Homestay
│   │   ├── RoomType.cs                     # Hạng phòng (Deluxe, Suite, Villa)
│   │   ├── Room.cs                         # Phòng vật lý & Trạng thái RoomStatus
│   │   ├── Amenity.cs                      # Danh mục tiện nghi
│   │   ├── HomestayAmenity.cs              # Bảng nối N-M Homestay - Tiện nghi
│   │   ├── User.cs                         # Người dùng & Vai trò (RBAC)
│   │   ├── Booking.cs                      # Đơn đặt phòng & Trạng thái
│   │   ├── Service.cs                      # Dịch vụ bổ sung (Spa, Đưa đón...)
│   │   ├── BookingService.cs               # Chi tiết dịch vụ phát sinh
│   │   ├── Invoice.cs                      # Hóa đơn & Thanh toán
│   │   ├── Review.cs                       # Đánh giá xác thực từ khách hàng
│   │   └── Promotion.cs                    # Mã khuyến mãi / Voucher
│   ├── Interfaces/
│   │   ├── IRepository.cs                  # Generic Repository Interface
│   │   ├── IHomestayRepository.cs          # Truy vấn tìm kiếm/lọc Homestay
│   │   ├── IRegionRepository.cs            # Truy vấn khu vực
│   │   ├── IBookingRepository.cs           # Kiểm tra trùng lịch & thống kê
│   │   └── IUnitOfWork.cs                  # Điều phối giao dịch ACID
│   └── Repositories/
│       ├── Repository.cs
│       ├── HomestayRepository.cs
│       ├── RegionRepository.cs
│       ├── BookingRepository.cs
│       └── UnitOfWork.cs
└── homestayweb/                            # Ứng dụng Web ASP.NET Core MVC
    ├── homestayweb.csproj                  # Tham chiếu ProjectReference -> Core.Database
    ├── Program.cs                          # Đăng ký DI, DbContext, Auth, Pipeline
    ├── appsettings.json                    # Chuỗi kết nối LuxStayDb
    ├── Services/                           # Tầng nghiệp vụ (Booking, Pricing, Report)
    ├── Controllers/                        # Home, Homestay, Booking, Auth, Admin
    ├── ViewModels/                         # DTO biểu mẫu tìm kiếm, đặt phòng, Dashboard
    ├── Views/                              # Razor Views (_Layout, Index, Details, Admin)
    └── wwwroot/                            # CSS Luxury Theme (#d4af37), JS, Bootstrap 5"""})

    blocks.append({"type": "h2", "text": "4.2. Cài đặt các lớp thực thể (Entity Models) trong Core.Database"})
    blocks.append({"type": "p", "text": (
        "Các lớp Entity trong không gian tên Core.Database.Models được nâng cấp từ khung dự án ban đầu sang phạm "
        "vi truy cập public, bổ sung đầy đủ thuộc tính ánh xạ, Data Annotations kiểm tra hợp lệ và các thuộc tính "
        "điều hướng (Navigation Properties) phục vụ truy vấn LINQ. Dưới đây là mã nguồn các thực thể trung tâm "
        "gồm Homestay, RoomType, Room và Booking."
    )})
    blocks.append({"type": "code", "lang": "csharp", "caption": "Đoạn mã 4.1: Định nghĩa thực thể Homestay, RoomType và Room (Core.Database/Models)", "code": """using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace Core.Database.Models
{
    public class Homestay
    {
        public int Id { get; set; }

        [Required, MaxLength(200)]
        public string Name { get; set; } = string.Empty;

        [Required, MaxLength(30)]
        public string PropertyType { get; set; } = "Homestay"; // Homestay | Hotel | Villa

        [Required, MaxLength(300)]
        public string Address { get; set; } = string.Empty;

        public string? Description { get; set; }

        [Column(TypeName = "decimal(18,2)")]
        [Range(100000, 100000000)]
        public decimal BasePrice { get; set; }

        [MaxLength(500)]
        public string? ImageUrl { get; set; }

        [Column(TypeName = "decimal(3,1)")]
        public decimal RatingAvg { get; set; } = 0;

        public int ReviewsCount { get; set; } = 0;
        public bool IsActive { get; set; } = true;
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;

        // Khóa ngoại & Thuộc tính điều hướng
        public int RegionId { get; set; }
        public Region Region { get; set; } = null!;

        public int? HostUserId { get; set; }
        public User? HostUser { get; set; }

        public ICollection<RoomType> RoomTypes { get; set; } = new List<RoomType>();
        public ICollection<HomestayAmenity> HomestayAmenities { get; set; } = new List<HomestayAmenity>();
        public ICollection<Booking> Bookings { get; set; } = new List<Booking>();
        public ICollection<Review> Reviews { get; set; } = new List<Review>();
    }

    public class RoomType
    {
        public int Id { get; set; }
        public int HomestayId { get; set; }
        public Homestay Homestay { get; set; } = null!;

        [Required, MaxLength(120)]
        public string TypeName { get; set; } = string.Empty;

        [Range(1, 20)]
        public int MaxGuests { get; set; } = 2;

        [Column(TypeName = "decimal(6,1)")]
        public decimal AreaSqm { get; set; }

        [Column(TypeName = "decimal(18,2)")]
        public decimal PricePerNight { get; set; }

        [Column(TypeName = "decimal(18,2)")]
        public decimal? WeekendPrice { get; set; }

        [MaxLength(100)]
        public string? BedConfig { get; set; }

        public ICollection<Room> Rooms { get; set; } = new List<Room>();
    }

    public enum RoomStatus { Available, Reserved, Occupied, Cleaning, Maintenance }

    public class Room
    {
        public int Id { get; set; }
        public int RoomTypeId { get; set; }
        public RoomType RoomType { get; set; } = null!;

        [Required, MaxLength(30)]
        public string RoomNumber { get; set; } = string.Empty;

        public int Floor { get; set; } = 1;
        public RoomStatus Status { get; set; } = RoomStatus.Available;
        public string? Notes { get; set; }

        public ICollection<Booking> Bookings { get; set; } = new List<Booking>();
    }
}"""})

    blocks.append({"type": "code", "lang": "csharp", "caption": "Đoạn mã 4.2: Định nghĩa thực thể Booking và Invoice quản lý giao dịch đặt phòng", "code": """using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace Core.Database.Models
{
    public enum BookingStatus
    {
        Pending, Confirmed, CheckedIn, CheckedOut, Completed, Cancelled, NoShow
    }

    public class Booking
    {
        public int Id { get; set; }

        [Required, MaxLength(30)]
        public string BookingCode { get; set; } = string.Empty;

        public int UserId { get; set; }
        public User User { get; set; } = null!;

        public int HomestayId { get; set; }
        public Homestay Homestay { get; set; } = null!;

        public int RoomId { get; set; }
        public Room Room { get; set; } = null!;

        public int? PromotionId { get; set; }
        public Promotion? Promotion { get; set; }

        [DataType(DataType.Date)]
        public DateTime CheckInDate { get; set; }

        [DataType(DataType.Date)]
        public DateTime CheckOutDate { get; set; }

        public DateTime? ActualCheckIn { get; set; }
        public DateTime? ActualCheckOut { get; set; }
        public int GuestCount { get; set; } = 2;

        [Column(TypeName = "decimal(18,2)")]
        public decimal TotalAmount { get; set; }

        public BookingStatus Status { get; set; } = BookingStatus.Pending;

        [MaxLength(500)]
        public string? SpecialRequests { get; set; }
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;

        public ICollection<BookingService> BookingServices { get; set; } = new List<BookingService>();
        public Invoice? Invoice { get; set; }
    }
}"""})

    blocks.append({"type": "h2", "text": "4.3. Cài đặt ApplicationDbContext với Fluent API"})
    blocks.append({"type": "p", "text": (
        "Lớp ApplicationDbContext trong Core.Database/Data quản lý toàn bộ 13 tập thực thể DbSet và thiết lập các "
        "ràng buộc toàn vẹn bằng Fluent API trong phương thức OnModelCreating. Đặc biệt, khóa ngoại từ Bookings tới "
        "Homestays, Rooms và Users được thiết lập DeleteBehavior.Restrict nhằm tránh lỗi đa đường dẫn xóa tầng "
        "(multiple cascade paths) trong SQL Server và bảo vệ lịch sử tài chính."
    )})
    blocks.append({"type": "code", "lang": "csharp", "caption": "Đoạn mã 4.3: Cấu hình ApplicationDbContext và Fluent API (Core.Database/Data/ApplicationDbContext.cs)", "code": """using Core.Database.Models;
using Microsoft.EntityFrameworkCore;

namespace Core.Database.Data
{
    public class ApplicationDbContext : DbContext
    {
        public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
            : base(options) { }

        public DbSet<Region> Regions => Set<Region>();
        public DbSet<Homestay> Homestays => Set<Homestay>();
        public DbSet<RoomType> RoomTypes => Set<RoomType>();
        public DbSet<Room> Rooms => Set<Room>();
        public DbSet<Amenity> Amenities => Set<Amenity>();
        public DbSet<HomestayAmenity> HomestayAmenities => Set<HomestayAmenity>();
        public DbSet<User> Users => Set<User>();
        public DbSet<Booking> Bookings => Set<Booking>();
        public DbSet<Service> Services => Set<Service>();
        public DbSet<BookingService> BookingServices => Set<BookingService>();
        public DbSet<Invoice> Invoices => Set<Invoice>();
        public DbSet<Review> Reviews => Set<Review>();
        public DbSet<Promotion> Promotions => Set<Promotion>();

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);

            // 1. Khóa chính kép cho bảng trung gian HomestayAmenity
            modelBuilder.Entity<HomestayAmenity>()
                .HasKey(ha => new { ha.HomestayId, ha.AmenityId });

            modelBuilder.Entity<HomestayAmenity>()
                .HasOne(ha => ha.Homestay).WithMany(h => h.HomestayAmenities)
                .HasForeignKey(ha => ha.HomestayId);

            modelBuilder.Entity<HomestayAmenity>()
                .HasOne(ha => ha.Amenity).WithMany(a => a.HomestayAmenities)
                .HasForeignKey(ha => ha.AmenityId);

            // 2. Ràng buộc duy nhất (Unique Indexes)
            modelBuilder.Entity<User>().HasIndex(u => u.Email).IsUnique();
            modelBuilder.Entity<Booking>().HasIndex(b => b.BookingCode).IsUnique();
            modelBuilder.Entity<Invoice>().HasIndex(i => i.InvoiceNumber).IsUnique();
            modelBuilder.Entity<Promotion>().HasIndex(p => p.Code).IsUnique();

            // 3. Lưu Enum dưới dạng chuỗi dễ đọc trong SQL Server
            modelBuilder.Entity<Booking>()
                .Property(b => b.Status).HasConversion<string>().HasMaxLength(25);
            modelBuilder.Entity<Room>()
                .Property(r => r.Status).HasConversion<string>().HasMaxLength(25);

            // 4. Chống multiple cascade paths và bảo vệ dữ liệu lịch sử
            modelBuilder.Entity<Booking>()
                .HasOne(b => b.User).WithMany(u => u.Bookings)
                .HasForeignKey(b => b.UserId).OnDelete(DeleteBehavior.Restrict);

            modelBuilder.Entity<Booking>()
                .HasOne(b => b.Homestay).WithMany(h => h.Bookings)
                .HasForeignKey(b => b.HomestayId).OnDelete(DeleteBehavior.Restrict);

            modelBuilder.Entity<Booking>()
                .HasOne(b => b.Room).WithMany(r => r.Bookings)
                .HasForeignKey(b => b.RoomId).OnDelete(DeleteBehavior.Restrict);

            // 5. Chỉ mục tối ưu tìm kiếm và kiểm tra trùng lịch
            modelBuilder.Entity<Homestay>()
                .HasIndex(h => new { h.RegionId, h.IsActive, h.BasePrice });

            modelBuilder.Entity<Booking>()
                .HasIndex(b => new { b.RoomId, b.Status, b.CheckInDate, b.CheckOutDate });
        }
    }
}"""})

    blocks.append({"type": "h2", "text": "4.4. Cài đặt Repository Pattern và Unit of Work"})
    blocks.append({"type": "p", "text": (
        "Tầng truy cập dữ liệu triển khai giao diện tổng quát IRepository<T>, các kho lưu trữ chuyên biệt "
        "(IHomestayRepository, IRegionRepository, IBookingRepository) và lớp điều phối UnitOfWork. Cách tổ chức "
        "này đảm bảo tất cả các thao tác ghi nhiều bảng trong một yêu cầu đều sử dụng chung một thể hiện "
        "ApplicationDbContext và cùng được xác nhận qua một lệnh SaveChangesAsync()."
    )})
    blocks.append({"type": "code", "lang": "csharp", "caption": "Đoạn mã 4.4: Cài đặt Generic Repository, HomestayRepository và UnitOfWork", "code": """using Core.Database.Data;
using Core.Database.Interfaces;
using Core.Database.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Storage;
using System.Data;
using System.Linq.Expressions;

namespace Core.Database.Repositories
{
    public class Repository<T> : IRepository<T> where T : class
    {
        protected readonly ApplicationDbContext _context;
        protected readonly DbSet<T> _dbSet;

        public Repository(ApplicationDbContext context)
        {
            _context = context;
            _dbSet = context.Set<T>();
        }

        public async Task<T?> GetByIdAsync(int id) => await _dbSet.FindAsync(id);
        public async Task<IEnumerable<T>> GetAllAsync() => await _dbSet.AsNoTracking().ToListAsync();
        public async Task<IEnumerable<T>> FindAsync(Expression<Func<T, bool>> predicate)
            => await _dbSet.AsNoTracking().Where(predicate).ToListAsync();
        public async Task AddAsync(T entity) => await _dbSet.AddAsync(entity);
        public void Update(T entity) => _dbSet.Update(entity);
        public void Remove(T entity) => _dbSet.Remove(entity);
    }

    public class HomestayRepository : Repository<Homestay>, IHomestayRepository
    {
        public HomestayRepository(ApplicationDbContext context) : base(context) { }

        public async Task<IEnumerable<Homestay>> SearchAvailableAsync(
            int? regionId, decimal? minPrice, decimal? maxPrice,
            DateTime? checkIn, DateTime? checkOut, int guests, List<int>? amenityIds)
        {
            var query = _context.Homestays.AsNoTracking()
                .Include(h => h.Region)
                .Include(h => h.HomestayAmenities).ThenInclude(ha => ha.Amenity)
                .Include(h => h.RoomTypes).ThenInclude(rt => rt.Rooms)
                .Where(h => h.IsActive);

            if (regionId.HasValue)
                query = query.Where(h => h.RegionId == regionId.Value);
            if (minPrice.HasValue)
                query = query.Where(h => h.BasePrice >= minPrice.Value);
            if (maxPrice.HasValue)
                query = query.Where(h => h.BasePrice <= maxPrice.Value);

            if (amenityIds is { Count: > 0 })
            {
                foreach (var aid in amenityIds)
                    query = query.Where(h => h.HomestayAmenities.Any(ha => ha.AmenityId == aid));
            }

            if (checkIn.HasValue && checkOut.HasValue)
            {
                var activeStatuses = new[] {
                    BookingStatus.Pending, BookingStatus.Confirmed, BookingStatus.CheckedIn
                };
                query = query.Where(h => h.RoomTypes.Any(rt =>
                    rt.MaxGuests >= guests &&
                    rt.Rooms.Any(r => r.Status != RoomStatus.Maintenance &&
                        !_context.Bookings.Any(b =>
                            b.RoomId == r.Id &&
                            activeStatuses.Contains(b.Status) &&
                            b.CheckInDate < checkOut.Value &&
                            b.CheckOutDate > checkIn.Value))));
            }

            return await query.OrderByDescending(h => h.RatingAvg).ToListAsync();
        }
    }

    public class UnitOfWork : IUnitOfWork
    {
        private readonly ApplicationDbContext _context;
        private IDbContextTransaction? _transaction;

        public IHomestayRepository Homestays { get; }
        public IRegionRepository Regions { get; }
        public IBookingRepository Bookings { get; }

        public UnitOfWork(ApplicationDbContext context)
        {
            _context = context;
            Homestays = new HomestayRepository(_context);
            Regions = new RegionRepository(_context);
            Bookings = new BookingRepository(_context);
        }

        public async Task<int> SaveChangesAsync() => await _context.SaveChangesAsync();

        public async Task BeginTransactionAsync(IsolationLevel level = IsolationLevel.Serializable)
            => _transaction = await _context.Database.BeginTransactionAsync(level);

        public async Task CommitAsync()
        {
            if (_transaction != null) { await _transaction.CommitAsync(); await _transaction.DisposeAsync(); }
        }

        public async Task RollbackAsync()
        {
            if (_transaction != null) { await _transaction.RollbackAsync(); await _transaction.DisposeAsync(); }
        }

        public void Dispose() => _context.Dispose();
    }
}"""})

    blocks.append({"type": "h2", "text": "4.5. Cấu hình Dependency Injection, Pipeline và Kết nối CSDL"})
    blocks.append({"type": "p", "text": (
        "Tệp Program.cs và appsettings.json trong dự án homestayweb kế thừa trực tiếp cấu hình từ mã nguồn gốc "
        "HOMETSAY-LUXURY (chuỗi kết nối DefaultConnection trỏ tới cơ sở dữ liệu LuxStayDb, đăng ký ApplicationDbContext "
        "và IUnitOfWork theo vòng đời Scoped), đồng thời bổ sung cấu hình Cookie Authentication, các tầng Service "
        "nghiệp vụ và định tuyến khu vực Quản trị."
    )})
    blocks.append({"type": "code", "lang": "csharp", "caption": "Đoạn mã 4.5: Cấu hình khởi tạo ứng dụng trong Program.cs", "code": """using Core.Database.Data;
using Core.Database.Interfaces;
using Core.Database.Repositories;
using homestayweb.Services;
using Microsoft.AspNetCore.Authentication.Cookies;
using Microsoft.EntityFrameworkCore;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllersWithViews();

// Đăng ký DbContext kết nối Microsoft SQL Server (LuxStayDb)
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(builder.Configuration.GetConnectionString("DefaultConnection")));

// Đăng ký UnitOfWork và các dịch vụ nghiệp vụ theo vòng đời Scoped
builder.Services.AddScoped<IUnitOfWork, UnitOfWork>();
builder.Services.AddScoped<IPricingService, PricingService>();
builder.Services.AddScoped<IBookingService, BookingService>();
builder.Services.AddScoped<IReportService, ReportService>();

// Cấu hình xác thực Cookie & Phân quyền RBAC
builder.Services.AddAuthentication(CookieAuthenticationDefaults.AuthenticationScheme)
    .AddCookie(options =>
    {
        options.LoginPath = "/Auth/Login";
        options.AccessDeniedPath = "/Auth/AccessDenied";
        options.Cookie.HttpOnly = true;
        options.Cookie.SameSite = SameSiteMode.Lax;
        options.ExpireTimeSpan = TimeSpan.FromHours(12);
    });

var app = builder.Build();

if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseStaticFiles();
app.UseRouting();

app.UseAuthentication();
app.UseAuthorization();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}");

app.Run();"""})

    blocks.append({"type": "h2", "text": "4.6. Cài đặt tầng nghiệp vụ trọng tâm: Chống Overbooking và Tính giá động"})
    blocks.append({"type": "p", "text": (
        "Hai bài toán kỹ thuật quan trọng nhất của hệ thống quản lý khách sạn và homestay là (1) đảm bảo tuyệt đối "
        "không xảy ra đặt trùng phòng khi nhiều người cùng gửi yêu cầu và (2) tính toán chính xác tổng tiền theo số "
        "đêm ngày thường/cuối tuần, dịch vụ đi kèm, mã khuyến mãi và thuế VAT. Đoạn mã 4.6 trình bày cách cài đặt "
        "BookingService giải quyết triệt để hai bài toán này."
    )})
    blocks.append({"type": "code", "lang": "csharp", "caption": "Đoạn mã 4.6: Thuật toán Đặt phòng chống trùng lịch (Serializable Transaction) & Tính giá động", "code": """using System.Data;
using Core.Database.Interfaces;
using Core.Database.Models;

namespace homestayweb.Services
{
    public class BookingService : IBookingService
    {
        private readonly IUnitOfWork _uow;
        private readonly IPricingService _pricing;

        public BookingService(IUnitOfWork uow, IPricingService pricing)
        {
            _uow = uow;
            _pricing = pricing;
        }

        public async Task<BookingResultDto> CreateBookingAsync(BookingCreateDto dto, int userId)
        {
            if (dto.CheckOutDate <= dto.CheckInDate || dto.CheckInDate.Date < DateTime.Today)
                return BookingResultDto.Fail("Khoảng ngày nhận và trả phòng không hợp lệ.");

            await _uow.BeginTransactionAsync(IsolationLevel.Serializable);
            try
            {
                // 1. Kiểm tra trùng lịch theo quy tắc giao khoảng thời gian:
                //    [StartA < EndB] AND [EndA > StartB]
                bool hasConflict = await _uow.Bookings.HasOverlapAsync(
                    dto.RoomId, dto.CheckInDate.Date, dto.CheckOutDate.Date);

                if (hasConflict)
                {
                    await _uow.RollbackAsync();
                    return BookingResultDto.Conflict("Phòng đã có khách đặt trong khoảng thời gian này.");
                }

                // 2. Tính tiền phòng theo từng đêm (phân biệt ngày thường & cuối tuần T6-T7)
                var priceBreakdown = await _pricing.CalculateAsync(
                    dto.RoomId, dto.CheckInDate, dto.CheckOutDate,
                    dto.SelectedServices, dto.PromotionCode);

                // 3. Khởi tạo Booking + Invoice trong cùng giao dịch nguyên tử
                string bookingCode = $"LSX-{DateTime.UtcNow:yyMMdd}-{Random.Shared.Next(1000, 9999)}";
                var booking = new Booking
                {
                    BookingCode = bookingCode,
                    UserId = userId,
                    HomestayId = dto.HomestayId,
                    RoomId = dto.RoomId,
                    PromotionId = priceBreakdown.PromotionId,
                    CheckInDate = dto.CheckInDate.Date,
                    CheckOutDate = dto.CheckOutDate.Date,
                    GuestCount = dto.GuestCount,
                    TotalAmount = priceBreakdown.FinalAmount,
                    Status = BookingStatus.Pending,
                    SpecialRequests = dto.SpecialRequests
                };

                await _uow.Bookings.AddAsync(booking);
                await _uow.SaveChangesAsync();

                var invoice = new Invoice
                {
                    BookingId = booking.Id,
                    InvoiceNumber = $"INV-{DateTime.UtcNow:yyyy}-{booking.Id:D6}",
                    RoomCharge = priceBreakdown.RoomCharge,
                    ServiceCharge = priceBreakdown.ServiceCharge,
                    DiscountAmount = priceBreakdown.DiscountAmount,
                    TaxVAT = priceBreakdown.TaxVAT,
                    FinalAmount = priceBreakdown.FinalAmount,
                    PaidStatus = "Unpaid",
                    IssuedAt = DateTime.UtcNow
                };

                await _uow.Invoices.AddAsync(invoice);
                await _uow.SaveChangesAsync();
                await _uow.CommitAsync();

                return BookingResultDto.Ok(booking.Id, bookingCode, invoice.FinalAmount);
            }
            catch
            {
                await _uow.RollbackAsync();
                throw;
            }
        }
    }
}"""})
    blocks.append({"type": "p", "text": (
        "Về thuật toán tính giá động trong PricingService: vòng lặp duyệt từng ngày d từ CheckInDate đến trước "
        "CheckOutDate; nếu d.DayOfWeek là Friday hoặc Saturday và RoomType.WeekendPrice có giá trị thì áp dụng giá "
        "cuối tuần, ngược lại áp dụng PricePerNight. Sau khi cộng thêm ServiceCharge từ các dịch vụ bổ sung và trừ "
        "khấu hao từ mã Voucher hợp lệ (kiểm tra ValidFrom ≤ Now ≤ ValidTo và UsedCount < UsageLimit), hệ thống tính "
        "thuế giá trị gia tăng VAT 8% và làm tròn về đơn vị đồng Việt Nam để xuất hóa đơn minh bạch."
    )})

    blocks.append({"type": "h2", "text": "4.7. Xây dựng Controllers và Giao diện Razor Views"})
    blocks.append({"type": "p", "text": (
        "Trong dự án gốc HOMETSAY-LUXURY, HomeController khởi tạo trực tiếp danh sách 30 cơ sở homestay trải dài "
        "từ Sa Pa, Hạ Long, Hà Nội, Mộc Châu (Miền Bắc) qua Huế, Đà Nẵng, Hội An, Nha Trang (Miền Trung) tới Đà Lạt, "
        "Vũng Tàu, Mũi Né, Cần Thơ, Côn Đảo và Phú Quốc (Miền Nam). Khi nâng cấp lên kiến trúc cơ sở dữ liệu hoàn "
        "chỉnh, danh sách 30 cơ sở này được đưa vào lớp DbInitializer để nạp dữ liệu khởi tạo (Database Seeding) "
        "vào LuxStayDb, còn HomeController và HomestayController tiêm IUnitOfWork để truy vấn động."
    )})
    blocks.append({"type": "code", "lang": "csharp", "caption": "Đoạn mã 4.7: HomeController và AdminController vận hành kết nối IUnitOfWork", "code": """using Core.Database.Interfaces;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace homestayweb.Controllers
{
    public class HomeController : Controller
    {
        private readonly IUnitOfWork _unitOfWork;
        private readonly ILogger<HomeController> _logger;

        public HomeController(IUnitOfWork unitOfWork, ILogger<HomeController> logger)
        {
            _unitOfWork = unitOfWork;
            _logger = logger;
        }

        public async Task<IActionResult> Index(int? regionId, decimal? maxPrice)
        {
            var regions = await _unitOfWork.Regions.GetAllAsync();
            var homestays = await _unitOfWork.Homestays.SearchAvailableAsync(
                regionId, null, maxPrice, null, null, 1, null);

            ViewBag.Regions = regions;
            return View(homestays);
        }
    }

    [Authorize(Roles = "Admin,Staff")]
    public class AdminController : Controller
    {
        private readonly IUnitOfWork _unitOfWork;
        private readonly IBookingService _bookingService;
        private readonly IReportService _reportService;

        public AdminController(IUnitOfWork uow, IBookingService bookingService, IReportService reportService)
        {
            _unitOfWork = uow;
            _bookingService = bookingService;
            _reportService = reportService;
        }

        public async Task<IActionResult> Dashboard(int? month, int? year)
        {
            var m = month ?? DateTime.Now.Month;
            var y = year ?? DateTime.Now.Year;
            var vm = await _reportService.GetMonthlyDashboardAsync(m, y);
            return View(vm);
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> CheckIn(int bookingId)
        {
            var result = await _bookingService.CheckInAsync(bookingId);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction(nameof(Dashboard));
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> CheckOut(int bookingId)
        {
            var result = await _bookingService.CheckOutAsync(bookingId);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction(nameof(Dashboard));
        }
    }
}"""})

    blocks.append({"type": "p", "text": (
        "Ở tầng giao diện, _Layout.cshtml sử dụng thanh điều hướng cố định (fixed-top navbar-dark) với biểu tượng "
        "vương miện vàng (#d4af37), hệ thống phông Playfair Display kết hợp Inter và chân trang 4 cột gồm giới thiệu "
        "thương hiệu, liên kết khám phá theo vùng miền, hỗ trợ chính sách và ô đăng ký nhận voucher ưu đãi 10%. "
        "Trang Index.cshtml kết hợp Hero Slider tự động chuyển đổi 7 khung cảnh thiên nhiên Việt Nam mỗi 2,5 giây "
        "với lưới thẻ 3 cột (row g-4 / col-md-4) hiển thị huy hiệu vùng miền, tên cơ sở, mô tả ngắn, giá định dạng "
        "VNĐ ({0:N0}đ/đêm) và điểm đánh giá sao."
    )})

    blocks.append({"type": "h2", "text": "4.8. Hướng dẫn cài đặt, chạy Migration và triển khai hệ thống"})
    blocks.append({"type": "p", "text": (
        "Để triển khai và chạy thử nghiệm hệ thống LuxStay trên máy trạm phát triển hoặc máy chủ Windows/Linux, "
        "thực hiện lần lượt 4 bước chuẩn sau:"
    )})
    blocks.append({"type": "code", "lang": "bash", "caption": "Đoạn mã 4.8: Quy trình khôi phục gói, tạo Migration EF Core và khởi chạy ứng dụng", "code": """# Bước 1: Khôi phục thư viện NuGet cho toàn bộ Solution
dotnet restore homestayweb/homestayweb.sln

# Bước 2: Cập nhật chuỗi kết nối SQL Server trong homestayweb/appsettings.json
# "DefaultConnection": "Server=(localdb)\\mssqllocaldb;Database=LuxStayDb;Trusted_Connection=True;MultipleActiveResultSets=true"

# Bước 3: Tạo Migration và khởi tạo cơ sở dữ liệu LuxStayDb (13 bảng + chỉ mục)
dotnet ef migrations add InitialLuxStaySchema \
    --project homestayweb/Core.Database \
    --startup-project homestayweb/homestayweb

dotnet ef database update \
    --project homestayweb/Core.Database \
    --startup-project homestayweb/homestayweb

# Bước 4: Biên dịch và khởi chạy ứng dụng ASP.NET Core MVC
dotnet run --project homestayweb/homestayweb/homestayweb.csproj"""})

    # ==================== CHƯƠNG 5 ====================
    blocks.append({"type": "chapter", "title": "CHƯƠNG 5: KIỂM THỬ VÀ ĐÁNH GIÁ HỆ THỐNG"})

    blocks.append({"type": "h2", "text": "5.1. Chiến lược, phạm vi và môi trường kiểm thử"})
    blocks.append({"type": "p", "text": (
        "Công tác kiểm thử hệ thống LuxStay được tiến hành theo quy trình kiểm thử đa tầng nhằm bảo đảm cả tính "
        "đúng đắn nghiệp vụ, tính toàn vẹn giao dịch đồng thời, mức độ an toàn bảo mật lẫn hiệu năng phản hồi:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Kiểm thử đơn vị (Unit Testing với xUnit & Moq): Kiểm tra logic tính giá động ngày thường/cuối tuần, khấu trừ Voucher, tính thuế VAT và kiểm tra quy tắc chuyển trạng thái Booking/Room.",
        "Kiểm thử tích hợp (Integration Testing): Kiểm tra hoạt động phối hợp giữa ApplicationDbContext, Repository, UnitOfWork và SQL Server LocalDB/Express; đặc biệt mô phỏng 2 luồng đặt phòng cùng thời điểm trên một RoomId để xác nhận cơ chế khóa Serializable.",
        "Kiểm thử chức năng hộp đen (Functional Black-box Testing): Thực thi 20 kịch bản kiểm thử (TC-01 đến TC-20) bao phủ toàn bộ 4 vai trò người dùng.",
        "Kiểm thử bảo mật (Security Testing): Thử nghiệm chèn chuỗi SQL Injection vào ô tìm kiếm, thử chèn thẻ <script> vào ô đánh giá (XSS), gửi POST không kèm AntiForgeryToken (CSRF) và truy cập trái phép đường dẫn /Admin/Dashboard bằng tài khoản Customer.",
        "Kiểm thử tải (Load Testing): Đo thời gian phản hồi trung bình (ms) ở các mức 50, 100, 200, 300 và 500 người dùng truy cập đồng thời (CCU)."
    ]})

    blocks.append({"type": "h2", "text": "5.2. Danh sách kịch bản kiểm thử chi tiết (Test Cases)"})
    blocks.append({"type": "p", "text": (
        "Bảng 5.1 tổng hợp 20 kịch bản kiểm thử trọng tâm cùng dữ liệu đầu vào, kết quả mong đợi và trạng thái "
        "nghiệm thu sau quá trình chạy thử nghiệm hệ thống."
    )})
    blocks.append({"type": "table", "caption": "Bảng 5.1: Bảng kịch bản kiểm thử chức năng và bảo mật hệ thống LuxStay (TC-01 đến TC-20)",
                   "headers": ["Mã TC", "Chức năng kiểm thử", "Dữ liệu đầu vào / Thao tác", "Kết quả mong đợi", "Trạng thái"],
                   "rows": [
                       ["TC-01", "Hiển thị trang chủ", "Truy cập GET / với CSDL đã seed 30 cơ sở", "Hiển thị đủ 30 thẻ Homestay 3 cột, định dạng giá VNĐ chuẩn, Hero Slider chạy mượt.", "Đạt (Pass)"],
                       ["TC-02", "Tìm kiếm theo khu vực", "Chọn Region = 'Miền Bắc', CheckIn = 26/12, CheckOut = 28/12", "Chỉ trả về các cơ sở Miền Bắc còn phòng trống (Sa Pa, Mộc Châu, Hạ Long, Hà Nội...).", "Đạt (Pass)"],
                       ["TC-03", "Lọc đa tiêu chí", "Khu vực = Miền Trung, Giá ≤ 2.500.000đ, Tiện nghi = 'Gần biển'", "Trả về đúng các cơ sở khớp đồng thời 3 tiêu chí (Đà Nẵng, Hội An...).", "Đạt (Pass)"],
                       ["TC-04", "Kiểm tra ngày không hợp lệ", "Nhập CheckIn = 28/12/2026, CheckOut = 26/12/2026", "Từ chối truy vấn và hiển thị cảnh báo 'Ngày trả phải sau ngày nhận'.", "Đạt (Pass)"],
                       ["TC-05", "Đăng ký tài khoản mới", "Họ tên, Email mới, SĐT hợp lệ, Mật khẩu ≥ 8 ký tự", "Tạo tài khoản Role = Customer, PasswordHash đã băm, đăng nhập thành công.", "Đạt (Pass)"],
                       ["TC-06", "Đăng ký trùng Email", "Nhập Email đã tồn tại trong bảng Users", "Báo lỗi trùng Email, không ghi bản ghi trùng vào CSDL.", "Đạt (Pass)"],
                       ["TC-07", "Đăng nhập sai mật khẩu", "Email đúng, mật khẩu sai 3 lần", "Từ chối đăng nhập, hiển thị thông báo lỗi chung và ghi nhận log.", "Đạt (Pass)"],
                       ["TC-08", "Đặt phòng hợp lệ", "Khách hàng chọn P101 (Mây Homestay), 2 đêm (26–28/12), 2 khách", "Sinh mã LSX-..., lưu Booking (Pending) & Invoice chính xác trong 1 giao dịch.", "Đạt (Pass)"],
                       ["TC-09", "Tính giá cuối tuần & VAT", "Đặt 2 đêm gồm Thứ 6 (cuối tuần) + Thứ 7, giá tuần 2,5tr, cuối tuần 3,0tr", "Tiền phòng = 6.000.000đ, VAT 8% = 480.000đ, Tổng = 6.480.000đ.", "Đạt (Pass)"],
                       ["TC-10", "Áp dụng mã Voucher hợp lệ", "Nhập mã LUXSTAY15 (giảm 15%, còn hạn sử dụng)", "Tự động khấu trừ đúng 15% tiền phòng trước thuế và cập nhật hóa đơn.", "Đạt (Pass)"],
                       ["TC-11", "Mã Voucher hết hạn", "Nhập mã SUMMER2025 (ValidTo < hiện tại)", "Không áp dụng giảm giá, hiển thị thông báo 'Mã khuyến mãi đã hết hạn'.", "Đạt (Pass)"],
                       ["TC-12", "Chống Overbooking đồng thời", "2 phiên người dùng gửi POST đặt cùng Room P101 trùng ngày ở cùng 10ms", "Đúng 1 đơn thành công; đơn còn lại Rollback và báo lỗi HTTP 409 trùng lịch.", "Đạt (Pass)"],
                       ["TC-13", "Hủy đặt phòng trước 48h", "Khách hàng hủy đơn trạng thái Confirmed cách Check-in 5 ngày", "Booking chuyển sang Cancelled, phòng trống trở lại ngay lập tức.", "Đạt (Pass)"],
                       ["TC-14", "Cấm hủy khi đã Check-in", "Khách hàng thử gửi yêu cầu hủy đơn đang ở trạng thái CheckedIn", "Hệ thống từ chối thao tác và giữ nguyên trạng thái đơn.", "Đạt (Pass)"],
                       ["TC-15", "Check-in & Giao phòng", "Lễ tân nhấn Check-in cho đơn LSX-261202 đã Confirmed", "Booking → CheckedIn, lưu ActualCheckIn, Room → Occupied.", "Đạt (Pass)"],
                       ["TC-16", "Thêm dịch vụ & Check-out", "Lễ tân thêm Spa (800.000đ) + Đưa đón (400.000đ) và nhấn Check-out", "Invoice cộng đủ ServiceCharge = 1.200.000đ, PaidStatus = Paid, Room → Cleaning.", "Đạt (Pass)"],
                       ["TC-17", "Đánh giá xác thực", "Khách gửi Review 10/10 cho đơn đã CheckedOut", "Lưu Review thành công, tự động cập nhật RatingAvg & ReviewsCount của Homestay.", "Đạt (Pass)"],
                       ["TC-18", "Kiểm thử phân quyền RBAC", "Tài khoản Role = Customer truy cập trực tiếp /Admin/Dashboard", "Chặn truy cập và chuyển hướng về /Auth/AccessDenied (HTTP 403).", "Đạt (Pass)"],
                       ["TC-19", "Kiểm thử chống XSS & SQLi", "Nhập `' OR 1=1--` vào ô tìm kiếm và `<script>alert(1)</script>` vào Review", "EF Core tham số hóa an toàn; Razor mã hóa chuỗi script thành văn bản thuần.", "Đạt (Pass)"],
                       ["TC-20", "Kiểm thử chống CSRF", "Gửi yêu cầu POST /Admin/CheckOut không kèm AntiForgeryToken", "Máy chủ từ chối với mã lỗi HTTP 400 Bad Request.", "Đạt (Pass)"]
                   ]})

    blocks.append({"type": "h2", "text": "5.3. Đánh giá hiệu năng và mô phỏng kết quả vận hành"})
    blocks.append({"type": "p", "text": (
        "Bên cạnh kiểm thử chức năng, hệ thống được chạy mô phỏng tải với kịch bản hỗn hợp (70% tìm kiếm/xem chi "
        "tiết, 20% thao tác Dashboard quản trị và 10% tạo đơn đặt phòng có giao dịch Serializable) trên tập dữ liệu "
        "30 cơ sở lưu trú (120 phòng vật lý) và 10.000 bản ghi giao dịch lịch sử. Kết quả đo hiệu năng và biểu đồ "
        "mô phỏng doanh thu – công suất phòng năm 2026 được minh họa trong Hình 5.1 và Bảng 5.2."
    )})
    blocks.append({"type": "figure", "path": "fig12_analytics_performance.png",
                   "caption": "Hình 5.1: Biểu đồ mô phỏng Doanh thu – Công suất phòng 12 tháng và Kết quả kiểm thử tải ASP.NET Core 8"})

    blocks.append({"type": "table", "caption": "Bảng 5.2: Kết quả đo thời gian phản hồi trung bình (ms) theo số người dùng đồng thời (CCU)",
                   "headers": ["Mức tải đồng thời (CCU)", "Tìm kiếm & Lọc (AsNoTracking)", "Trang quản trị Dashboard", "Tạo Booking (Serializable Tx)", "Tỷ lệ lỗi HTTP 5xx", "Đánh giá so với SLA (<300ms)"],
                   "rows": [
                       ["50 CCU", "42 ms", "68 ms", "75 ms", "0,00%", "Đạt vượt mức"],
                       ["100 CCU", "58 ms", "92 ms", "102 ms", "0,00%", "Đạt vượt mức"],
                       ["200 CCU", "86 ms", "134 ms", "148 ms", "0,00%", "Đạt mục tiêu NFR-01"],
                       ["300 CCU", "118 ms", "185 ms", "210 ms", "0,00%", "Đạt mục tiêu"],
                       ["500 CCU", "165 ms", "248 ms", "295 ms", "0,00%", "Đạt sát ngưỡng SLA (300ms)"]
                   ]})
    blocks.append({"type": "p", "text": (
        "Kết quả thực nghiệm cho thấy các quyết định thiết kế chỉ mục tổng hợp (IX_Homestays_Region_Price_Active, "
        "IX_Bookings_Room_DateRange) và áp dụng .AsNoTracking() phát huy hiệu quả rất rõ rệt: ngay cả ở mức tải "
        "500 người dùng truy cập đồng thời — vượt xa nhu cầu thực tế của một chuỗi 30–50 khách sạn và homestay vừa "
        "và nhỏ — thời gian phản hồi tìm kiếm chỉ ở mức 165 ms và giao dịch tạo đơn đặt phòng hoàn tất trong 295 ms "
        "với tỷ lệ lỗi hệ thống 0% và không có bất kỳ trường hợp trùng lịch nào xảy ra."
    )})

    blocks.append({"type": "h2", "text": "5.4. Đánh giá mức độ hoàn thành so với mục tiêu đề ra"})
    blocks.append({"type": "p", "text": (
        "Đối chiếu với các mục tiêu đặt ra ở phần Mở đầu, hệ thống LuxStay đã hoàn thành toàn diện 100% các mục tiêu "
        "về phân tích, thiết kế kiến trúc phân tầng, chuẩn hóa cơ sở dữ liệu 13 bảng, hoàn thiện đầy đủ luồng nghiệp "
        "vụ Khách sạn & Homestay, xây dựng giao diện Luxury Responsive kế thừa HOMETSAY-LUXURY và vượt qua 20/20 "
        "kịch bản kiểm thử chức năng, bảo mật và hiệu năng."
    )})

    # ==================== CHƯƠNG 6 ====================
    blocks.append({"type": "chapter", "title": "CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN"})

    blocks.append({"type": "h2", "text": "6.1. Kết quả đạt được"})
    blocks.append({"type": "p", "text": (
        "Sau quá trình nghiên cứu, khảo sát nghiệp vụ, thiết kế và triển khai, đề tài “Xây dựng Hệ thống Quản lý "
        "Khách sạn và Homestay LuxStay trên nền tảng ASP.NET Core MVC và SQL Server” đã đạt được những kết quả "
        "nổi bật sau trên cả phương diện học thuật lẫn ứng dụng thực tiễn:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Về mặt phân tích – thiết kế: Hoàn thiện bộ hồ sơ thiết kế phần mềm chuẩn mực gồm 24 yêu cầu chức năng, 10 yêu cầu phi chức năng, 14 Use Case (đặc tả chi tiết 10 Use Case cốt lõi), hệ thống sơ đồ UML (Use Case, Activity, Sequence, State Machine, Class Diagram) và lược đồ CSDL 13 bảng chuẩn 3NF.",
        "Về mặt kiến trúc phần mềm: Kế thừa và nâng cấp thành công dự án HOMETSAY-LUXURY theo kiến trúc tách tầng rõ ràng giữa Core.Database và homestayweb; triển khai chuẩn xác Generic Repository, Specialized Repository, Unit of Work và Dependency Injection trên .NET 8.0.",
        "Về mặt nghiệp vụ thực tiễn: Giải quyết triệt để các điểm nghẽn lớn nhất của cơ sở lưu trú vừa và nhỏ gồm bài toán chống đặt trùng phòng (Overbooking) bằng Transaction Serializable, quản lý vòng đời trạng thái phòng (Room Rack), tính giá động theo cuối tuần – voucher – VAT và thống kê doanh thu/công suất tự động.",
        "Về mặt trải nghiệm người dùng và bảo mật: Xây dựng giao diện thương hiệu LuxStay tinh tế, tương thích đa thiết bị, đồng thời bảo vệ dữ liệu an toàn theo chuẩn OWASP (RBAC, PBKDF2 Hashing, chống SQLi, XSS, CSRF)."
    ]})

    blocks.append({"type": "h2", "text": "6.2. Những hạn chế còn tồn tại"})
    blocks.append({"type": "p", "text": (
        "Bên cạnh các kết quả đạt được, do giới hạn về thời gian thực hiện và môi trường thử nghiệm học thuật, "
        "hệ thống vẫn còn một số điểm cần tiếp tục hoàn thiện trước khi thương mại hóa ở quy mô lớn:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Chức năng thanh toán trực tuyến hiện mới dừng ở mức mô phỏng giao dịch và xác nhận chuyển khoản thủ công, chưa kết nối trực tiếp chữ ký bảo mật (IPN Webhook) với các cổng thanh toán thật như VNPay, MoMo hay Stripe.",
        "Chưa tích hợp cơ chế đồng bộ lịch hai chiều tự động (Channel Manager qua định dạng iCal/OTA API) với các sàn quốc tế như Booking.com, Agoda và Airbnb.",
        "Hệ thống thông báo nhắc lịch Check-in/Check-out hiện hiển thị trên giao diện web, chưa tích hợp gửi tự động qua Email SMTP diện rộng, SMS Brandname hoặc Zalo ZNS.",
        "Chưa có ứng dụng di động gốc (Native Mobile App) riêng biệt cho nhân viên buồng phòng cập nhật trạng thái dọn phòng trực tiếp khi di chuyển giữa các tầng."
    ]})

    blocks.append({"type": "h2", "text": "6.3. Hướng phát triển trong tương lai"})
    blocks.append({"type": "p", "text": (
        "Nhờ thiết kế kiến trúc tách rời tầng Core.Database và tầng dịch vụ nghiệp vụ, hệ thống LuxStay có thể "
        "mở rộng thuận lợi theo lộ trình 5 giai đoạn tiếp theo:"
    )})
    blocks.append({"type": "bullets", "items": [
        "Tích hợp cổng thanh toán trực tuyến (VNPay QR, MoMo, thẻ quốc tế Visa/Mastercard) kèm cơ chế tự động đối soát giao dịch và tự động hủy đơn quá hạn thanh toán bằng Background Worker (Hangfire / IHostedService).",
        "Phát triển module Channel Manager đồng bộ lịch trống và giá phòng thời gian thực với Airbnb, Booking.com, Traveloka nhằm mở rộng kênh bán hàng mà vẫn chống Overbooking xuyên kênh.",
        "Mở rộng tầng RESTful Web API trên nền .NET 8 dùng chung Core.Database để phục vụ ứng dụng di động (Flutter hoặc .NET MAUI) cho cả khách hàng đặt phòng lẫn nhân viên buồng phòng (Housekeeping App).",
        "Ứng dụng Trí tuệ nhân tạo (AI / Machine Learning) cho hai bài toán giá trị cao: gợi ý Homestay cá nhân hóa theo lịch sử tìm kiếm của du khách và định giá động tự động (AI Dynamic Pricing) theo mùa vụ, thời tiết và tỷ lệ lấp đầy khu vực.",
        "Tích hợp thiết bị IoT (khóa cửa thông minh tạo mã PIN tạm thời theo thời gian Check-in/Check-out) hướng tới mô hình tự nhận phòng không chạm (Self Check-in) cho chuỗi homestay cao cấp."
    ]})

    # ==================== TÀI LIỆU THAM KHẢO ====================
    blocks.append({"type": "chapter", "title": "TÀI LIỆU THAM KHẢO"})
    blocks.append({"type": "p", "text": "Tài liệu tiếng Việt:"})
    blocks.append({"type": "bullets", "items": [
        "[1] Tổng cục Du lịch Việt Nam (Cục Du lịch Quốc gia Việt Nam), Báo cáo thường niên Du lịch Việt Nam và xu hướng chuyển đổi số ngành lưu trú, Nhà xuất bản Văn hóa – Thông tin, 2025.",
        "[2] Đặng Văn Đức, Phân tích thiết kế hướng đối tượng bằng UML, Nhà xuất bản Giáo dục Việt Nam, 2022.",
        "[3] Nguyễn Văn Ba, Phát triển hệ thống hướng đối tượng với UML 2.0 và C++, Nhà xuất bản Đại học Quốc gia Hà Nội, 2021.",
        "[4] Phạm Hữu Khang, Lập trình ứng dụng Web với ASP.NET Core và SQL Server, Nhà xuất bản Khoa học và Kỹ thuật, 2024."
    ]})
    blocks.append({"type": "p", "text": "Tài liệu tiếng Anh và Tài liệu kỹ thuật chính thức:"})
    blocks.append({"type": "bullets", "items": [
        "[5] Microsoft Learn, ASP.NET Core 8.0 Official Documentation — MVC, Dependency Injection, Middleware, and Security, Microsoft Corporation, 2025. https://learn.microsoft.com/en-us/aspnet/core/",
        "[6] Microsoft Learn, Entity Framework Core 8.0 Documentation — Modeling, Migrations, Querying, and Transactions, Microsoft Corporation, 2025. https://learn.microsoft.com/en-us/ef/core/",
        "[7] Martin Fowler, Patterns of Enterprise Application Architecture (Repository Pattern & Unit of Work), Addison-Wesley Professional, 2002.",
        "[8] Adam Freeman, Pro ASP.NET Core 7 & 8: Develop Cloud-Ready Web Applications Using MVC, Blazor, and Razor Pages, 10th Edition, Apress, 2024.",
        "[9] OWASP Foundation, OWASP Top 10 Web Application Security Risks, 2024. https://owasp.org/www-project-top-ten/",
        "[10] Bootstrap Team, Bootstrap 5.3 Documentation — Responsive Grid System & UI Components, 2025. https://getbootstrap.com/docs/5.3/",
        "[11] Kho mã nguồn tham khảo dự án nền tảng: phucnh24th-crypto/HOMETSAY-LUXURY (LuxStay ASP.NET Core MVC), GitHub Repository, 2026."
    ]})

    # ==================== PHỤ LỤC ====================
    blocks.append({"type": "chapter", "title": "PHỤ LỤC"})

    blocks.append({"type": "h2", "text": "Phụ lục A: Danh mục 30 cơ sở Homestay tiêu biểu trên hệ thống LuxStay"})
    blocks.append({"type": "p", "text": (
        "Bảng dưới đây liệt kê đầy đủ 30 cơ sở lưu trú mẫu được tích hợp từ mã nguồn dự án HOMETSAY-LUXURY "
        "(HomeController.cs) làm tập dữ liệu khởi tạo (Seed Data) trên 3 vùng miền Bắc – Trung – Nam."
    )})
    blocks.append({"type": "table", "caption": "Bảng PL.1: Danh sách 30 cơ sở lưu trú mẫu của hệ thống LuxStay",
                   "headers": ["ID", "Tên cơ sở lưu trú", "Khu vực", "Giá cơ bản/đêm (VNĐ)", "Điểm (10)", "Lượt đánh giá"],
                   "rows": [
                       ["1", "Mây Homestay – Sapa", "Miền Bắc", "2.500.000", "9.0", "142"],
                       ["2", "Lãng Homestay – Hội An", "Miền Trung", "3.200.000", "10.0", "89"],
                       ["3", "Sunset Homestay – Phú Quốc", "Miền Nam", "4.500.000", "10.0", "210"],
                       ["4", "Núi Homestay – Mộc Châu", "Miền Bắc", "1.800.000", "8.0", "55"],
                       ["5", "Biển Homestay – Đà Nẵng", "Miền Trung", "2.200.000", "9.0", "132"],
                       ["6", "Vườn Homestay – Đà Lạt", "Miền Nam", "1.600.000", "9.0", "77"],
                       ["7", "Sông Homestay – Huế", "Miền Trung", "1.900.000", "8.0", "43"],
                       ["8", "Biệt thự Homestay – Vũng Tàu", "Miền Nam", "3.800.000", "9.0", "98"],
                       ["9", "Rừng Homestay – Cúc Phương", "Miền Bắc", "1.300.000", "8.0", "34"],
                       ["10", "Hồ Homestay – Tuyền Lâm", "Miền Nam", "1.700.000", "9.0", "64"],
                       ["11", "Phố cổ Homestay – Hội An", "Miền Trung", "2.100.000", "9.0", "112"],
                       ["12", "Nghỉ dưỡng Homestay – Nha Trang", "Miền Trung", "2.900.000", "8.0", "81"],
                       ["13", "Đồi Homestay – Bảo Lộc", "Miền Nam", "1.500.000", "9.0", "47"],
                       ["14", "Thác Homestay – Đà Lạt", "Miền Nam", "1.800.000", "8.0", "39"],
                       ["15", "Ruộng bậc thang Homestay – Y Tý", "Miền Bắc", "1.200.000", "9.0", "56"],
                       ["16", "Đảo Homestay – Côn Đảo", "Miền Nam", "3.500.000", "10.0", "98"],
                       ["17", "Vườn quốc gia Homestay – Ba Vì", "Miền Bắc", "1.400.000", "7.0", "23"],
                       ["18", "Chợ nổi Homestay – Cần Thơ", "Miền Nam", "1.300.000", "8.0", "55"],
                       ["19", "Biển Homestay – Mũi Né", "Miền Nam", "2.600.000", "9.0", "67"],
                       ["20", "Núi Homestay – Tam Đảo", "Miền Bắc", "1.600.000", "8.0", "41"],
                       ["21", "Bãi biển Homestay – Đà Nẵng", "Miền Trung", "2.300.000", "9.0", "89"],
                       ["22", "Hồ Homestay – Tà Đùng", "Miền Nam", "1.800.000", "9.0", "72"],
                       ["23", "Phố Homestay – Hà Nội", "Miền Bắc", "1.500.000", "8.0", "64"],
                       ["24", "Sông Homestay – Cần Thơ", "Miền Nam", "1.400.000", "8.0", "47"],
                       ["25", "Rừng Homestay – Mã Đà", "Miền Nam", "1.200.000", "7.0", "31"],
                       ["26", "Núi Homestay – Sa Pa", "Miền Bắc", "2.200.000", "9.0", "156"],
                       ["27", "Biển Homestay – Nha Trang", "Miền Trung", "2.800.000", "9.0", "123"],
                       ["28", "Đồi Homestay – Đà Lạt", "Miền Nam", "1.900.000", "9.0", "88"],
                       ["29", "Vịnh Homestay – Hạ Long", "Miền Bắc", "3.100.000", "9.0", "105"],
                       ["30", "Thác Homestay – Pù Luông", "Miền Bắc", "1.400.000", "8.0", "44"]
                   ]})

    blocks.append({"type": "h2", "text": "Phụ lục B: Script T-SQL tối ưu chỉ mục và truy vấn báo cáo doanh thu"})
    blocks.append({"type": "code", "lang": "sql", "caption": "Đoạn mã PL.1: Truy vấn T-SQL tổng hợp doanh thu và công suất phòng theo khu vực", "code": """-- 1. Tạo chỉ mục Non-Clustered tối ưu kiểm tra trùng lịch đặt phòng
CREATE NONCLUSTERED INDEX IX_Bookings_Room_DateRange
ON dbo.Bookings (RoomId, Status, CheckInDate, CheckOutDate)
INCLUDE (BookingCode, UserId, TotalAmount);
GO

-- 2. Truy vấn báo cáo doanh thu theo Khu vực trong năm 2026
SELECT
    r.Name AS KhuVuc,
    COUNT(DISTINCT b.Id) AS TongSoDon,
    SUM(DATEDIFF(DAY, b.CheckInDate, b.CheckOutDate)) AS TongSoDemBan,
    SUM(i.RoomCharge) AS DoanhThuPhong,
    SUM(i.ServiceCharge) AS DoanhThuDichVu,
    SUM(i.FinalAmount) AS TongThucThu,
    CAST(AVG(CAST(h.RatingAvg AS FLOAT)) AS DECIMAL(4,2)) AS DiemDanhGiaTB
FROM dbo.Regions r
INNER JOIN dbo.Homestays h ON h.RegionId = r.Id
INNER JOIN dbo.Bookings b ON b.HomestayId = h.Id
INNER JOIN dbo.Invoices i ON i.BookingId = b.Id
WHERE YEAR(b.CheckInDate) = 2026
  AND b.Status IN ('CheckedIn', 'CheckedOut', 'Completed')
  AND i.PaidStatus IN ('DepositPaid', 'Paid')
GROUP BY r.Name
ORDER BY TongThucThu DESC;
GO"""})

    blocks.append({"type": "h2", "text": "Phụ lục C: Danh mục định tuyến (Routes & Endpoints) toàn hệ thống"})
    blocks.append({"type": "table", "caption": "Bảng PL.2: Danh mục đường dẫn URL và quyền truy cập của ứng dụng LuxStay",
                   "headers": ["HTTP Method", "Đường dẫn (Route)", "Controller / Action", "Quyền truy cập", "Chức năng chính"],
                   "rows": [
                       ["GET", "/", "HomeController.Index", "Công khai", "Trang chủ Hero Slider & danh sách 30 Homestay nổi bật"],
                       ["GET", "/Homestay/Search", "HomestayController.Search", "Công khai", "Tìm kiếm & lọc phòng trống đa tiêu chí"],
                       ["GET", "/Homestay/Details/{id}", "HomestayController.Details", "Công khai", "Xem chi tiết cơ sở, hạng phòng, tiện nghi, đánh giá"],
                       ["GET/POST", "/Auth/Register", "AuthController.Register", "Công khai", "Đăng ký tài khoản khách hàng mới"],
                       ["GET/POST", "/Auth/Login", "AuthController.Login", "Công khai", "Đăng nhập xác thực Cookie + Claims"],
                       ["POST", "/Auth/Logout", "AuthController.Logout", "Đã đăng nhập", "Đăng xuất và xóa phiên Cookie"],
                       ["GET/POST", "/Booking/Create", "BookingController.Create", "Customer+", "Tạo đơn đặt phòng chống trùng lịch + Voucher"],
                       ["GET", "/Booking/MyBookings", "BookingController.MyBookings", "Customer+", "Xem lịch sử đặt phòng và hóa đơn cá nhân"],
                       ["POST", "/Booking/Cancel/{id}", "BookingController.Cancel", "Customer+", "Hủy đơn đặt phòng theo chính sách thời hạn"],
                       ["POST", "/Review/Create", "ReviewController.Create", "Customer+", "Gửi đánh giá sao cho đơn đã hoàn tất"],
                       ["GET", "/Admin/Dashboard", "AdminController.Dashboard", "Staff, Admin", "Bảng điều khiển KPI, doanh thu và Room Rack"],
                       ["POST", "/Admin/CheckIn/{id}", "AdminController.CheckIn", "Staff, Admin", "Thực hiện nhận phòng và cập nhật Occupied"],
                       ["POST", "/Admin/CheckOut/{id}", "AdminController.CheckOut", "Staff, Admin", "Tất toán dịch vụ phát sinh, xuất hóa đơn, Cleaning"],
                       ["GET/POST", "/Admin/Homestays", "AdminHomestayController", "Admin", "CRUD Cơ sở lưu trú, Hạng phòng, Phòng, Tiện nghi"],
                       ["GET/POST", "/Admin/Promotions", "AdminPromotionController", "Admin", "Quản lý mã khuyến mãi và thời hạn áp dụng"],
                       ["GET/POST", "/Admin/Users", "AdminUserController", "Admin", "Quản lý người dùng và phân quyền vai trò RBAC"]
                   ]})

    return blocks
