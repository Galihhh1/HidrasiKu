// ==========================================
// HIDRASIKU - FRONTEND JAVASCRIPT
// ==========================================


// ==========================================
// KONFIGURASI APLIKASI
// ==========================================

// Menggunakan alamat server yang sama dengan frontend
const API_URL = window.location.origin;

// Ukuran satu gelas air dalam mililiter
const UKURAN_GELAS = 250;

// Menyimpan ID rencana hidrasi yang sedang aktif
let activePlanId = null;

// Menyimpan data rencana hidrasi
let currentPlan = null;


// ==========================================
// ELEMENT HTML
// ==========================================

// Mengambil elemen formulir hidrasi
const hydrationForm = document.getElementById("hydrationForm");

// Mengambil elemen notifikasi
const notification = document.getElementById("notification");


// ==========================================
// NOTIFIKASI
// ==========================================

function showNotification(message, type = "success") {

    // Menampilkan pesan notifikasi
    notification.textContent = message;

    // Menentukan jenis notifikasi success atau error
    notification.className = `notification-box mt-3 ${type}`;

    // Menampilkan elemen notifikasi
    notification.hidden = false;
}


// ==========================================
// FORMAT ANGKA
// ==========================================

function formatNumber(value) {

    // Mengubah angka menjadi format lokal Indonesia
    return Number(value || 0).toLocaleString("id-ID");
}


// ==========================================
// TANGGAL HARI INI
// ==========================================

function showCurrentDate() {

    // Mengambil elemen tanggal pada dashboard
    const dateElement = document.getElementById("currentDate");

    // Mengambil tanggal saat ini
    const today = new Date();

    // Mengubah tanggal menjadi format bahasa Indonesia
    dateElement.textContent = today.toLocaleDateString("id-ID", {
        weekday: "long",
        day: "numeric",
        month: "long",
        year: "numeric"
    });
}


// ==========================================
// MEMPERBARUI DASHBOARD HIDRASIKU
// ==========================================

function updateDashboard(data) {

    // Mengambil target kebutuhan air dari backend
    const target = Number(data.target_air_ml || 0);

    // Mengambil jumlah gelas yang sudah diminum
    const glassesConsumed = Number(data.gelas_diminum || 0);

    // Mengambil total jumlah gelas dari backend
    const totalGlasses = Number(data.total_gelas || 0);

    // Menghitung jumlah air yang sudah diminum
    const consumed = glassesConsumed * UKURAN_GELAS;

    // Menghitung sisa kebutuhan air
    const remaining = Math.max(0, target - consumed);

    // Mengambil persentase progres dari backend
    const percent = Math.min(
        100,
        Number(data.persentase_progres || 0)
    );


    // ==========================================
    // MEMPERBARUI KARTU RINGKASAN
    // ==========================================

    document.getElementById("targetValue").innerHTML =
        `${formatNumber(target)} <small>ml</small>`;

    document.getElementById("consumedValue").innerHTML =
        `${formatNumber(consumed)} <small>ml</small>`;

    document.getElementById("remainingValue").innerHTML =
        `${formatNumber(remaining)} <small>ml</small>`;


    // ==========================================
    // MEMPERBARUI PROGRES HIDRASI
    // ==========================================

    document.getElementById("progressPercent").textContent =
        `${percent}%`;

    document.getElementById("glassProgress").textContent =
        `${glassesConsumed} / ${totalGlasses}`;

    document.getElementById("progressBar").style.width =
        `${percent}%`;


    // Memperbarui lingkaran progres hidrasi
    document.querySelector(".progress-circle").style.background =
        `conic-gradient(
            #45D6F5 ${percent * 3.6}deg,
            #1A4057 ${percent * 3.6}deg
        )`;


    // ==========================================
    // PESAN BERDASARKAN PROGRES
    // ==========================================

    let message = "Ayo mulai minum air secara teratur!";

    if (percent >= 100) {

        // Pesan ketika target harian tercapai
        message = "Hebat! Target hidrasi harianmu tercapai.";

    } else if (percent >= 50) {

        // Pesan ketika progres mencapai minimal 50%
        message = "Bagus! Kamu sudah mencapai lebih dari setengah target.";

    } else if (percent > 0) {

        // Pesan ketika pengguna mulai mencatat konsumsi air
        message = "Terus semangat! Jangan lupa minum air.";
    }

    document.getElementById("progressMessage").textContent = message;
}


// ==========================================
// MENAMPILKAN JADWAL MINUM
// ==========================================

function renderSchedule(schedule) {

    // Mengambil elemen daftar jadwal minum
    const scheduleList = document.getElementById("scheduleList");

    // Memeriksa apakah jadwal tersedia
    if (!Array.isArray(schedule) || schedule.length === 0) {

        scheduleList.innerHTML = `
            <div class="empty-state">
                <i class="bi bi-calendar2-plus"></i>
                <p>Belum ada jadwal minum.</p>
                <span>Buat rencana hidrasi terlebih dahulu.</span>
            </div>
        `;

        return;
    }


    // Membuat tampilan setiap jadwal minum
    scheduleList.innerHTML = schedule.map((item, index) => {

        // Mengambil waktu minum dari data backend
        const time = item.waktu || item.jam || item.time || "--:--";

        // Memeriksa status konsumsi air
        const completed =
            item.status === "sudah diminum" ||
            item.status === "sudah_diminum" ||
            item.sudah_diminum === true;

        return `
            <div class="schedule-item">

                <div class="schedule-time">
                    ${time}
                </div>

                <div class="schedule-info">
                    <strong>Gelas ${index + 1}</strong>
                    <span>
                        ${completed ? "Sudah diminum" : "250 ml air putih"}
                    </span>
                </div>

                <div class="schedule-status">
                    <i class="bi ${
                        completed
                            ? "bi-check-circle-fill"
                            : "bi-droplet"
                    }"></i>
                </div>

            </div>
        `;


    }).join("");

    // ==========================================
    // TOMBOL MENANDAI GELAS SUDAH DIMINUM
    // ==========================================

    // Menambahkan tombol pencatatan konsumsi air
    scheduleList.innerHTML += `
        <button
            type="button"
            class="btn btn-hydration w-100 mt-3"
            id="markDrinkButton"
            ${schedule.every(item =>
                item.status === "sudah diminum"
            ) ? "disabled" : ""}
        >
            <i class="bi bi-check-circle me-2"></i>
            Tandai Sudah Minum
        </button>
    `;

    // Menghubungkan tombol dengan fungsi pencatatan minum
    document.getElementById("markDrinkButton")
        .addEventListener("click", markDrink);
}


// ==========================================
// MENCATAT KONSUMSI AIR
// ==========================================

async function markDrink() {

    // Memastikan pengguna sudah memiliki rencana hidrasi
    if (!activePlanId) {
        showNotification(
            "Buat rencana hidrasi terlebih dahulu.",
            "error"
        );
        return;
    }

    // Mengambil tombol pencatatan minum
    const drinkButton = document.getElementById("markDrinkButton");

    // Mencegah tombol ditekan berulang kali saat proses berjalan
    if (drinkButton.disabled) return;

    drinkButton.disabled = true;
    drinkButton.innerHTML = `
        <span class="spinner-border spinner-border-sm me-2"></span>
        Mencatat...
    `;

    try {

        // Mengirim ID rencana ke endpoint pencatatan minum
        const response = await fetch(
            `${API_URL}/api/hidrasi/minum`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    id_rencana: activePlanId
                })
            }
        );

        // Membaca respons dari backend
        const result = await response.json();

        // Memeriksa apakah pencatatan berhasil
        if (!response.ok) {
            throw new Error(
                result.detail || "Gagal mencatat konsumsi air."
            );
        }

        // Menampilkan pesan keberhasilan
        showNotification(
            result.pesan || "Berhasil mencatat satu gelas air!",
            "success"
        );

        // Memuat ulang progres dan jadwal dari backend
        await loadPlanData();

    } catch (error) {

        // Menampilkan detail kesalahan di console
        console.error("Kesalahan pencatatan minum:", error);

        // Menampilkan pesan kesalahan kepada pengguna
        showNotification(
            error.message.includes("Failed to fetch")
                ? "Tidak dapat terhubung ke server."
                : error.message,
            "error"
        );

    } finally {

        // Memuat ulang tampilan tombol jika masih tersedia
        const updatedButton = document.getElementById("markDrinkButton");

        if (updatedButton) {
            updatedButton.disabled = false;
            updatedButton.innerHTML = `
                <i class="bi bi-check-circle me-2"></i>
                Tandai Sudah Minum
            `;
        }
    }
}


// ==========================================
// MEMBUAT RENCANA HIDRASI
// ==========================================

hydrationForm.addEventListener("submit", async function(event) {

    // Mencegah halaman melakukan reload ketika formulir dikirim
    event.preventDefault();

    // Mengambil tombol submit pada formulir
    const submitButton = hydrationForm.querySelector(
        'button[type="submit"]'
    );


    // ==========================================
    // MENGAMBIL DATA FORMULIR
    // ==========================================

    const requestData = {

        nama: document.getElementById("nama").value.trim(),

        berat_badan: Number(
            document.getElementById("berat_badan").value
        ),

        aktivitas: document.getElementById("aktivitas").value,

        suhu: Number(
            document.getElementById("suhu").value
        ),

        jam_bangun: document.getElementById("jam_bangun").value,

        jam_tidur: document.getElementById("jam_tidur").value
    };


    // Menonaktifkan tombol selama proses berlangsung
    submitButton.disabled = true;

    submitButton.textContent = "Menghitung...";


    try {

        // ==========================================
        // MENGIRIM DATA KE BACKEND FASTAPI
        // ==========================================

        const response = await fetch(
            `${API_URL}/api/hidrasi/rencana`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(requestData)
            }
        );


        // Mengubah respons backend menjadi JSON
        const result = await response.json();


        // Memeriksa apakah respons berhasil
        if (!response.ok) {

            const errorMessage =
                result.detail ||
                result.pesan ||
                "Gagal membuat rencana hidrasi.";

            throw new Error(
                typeof errorMessage === "string"
                    ? errorMessage
                    : JSON.stringify(errorMessage)
            );
        }


    
        // ==========================================
        // MENYIMPAN RENCANA HIDRASI
        // ==========================================

        // Menyimpan ID rencana yang diberikan backend
        activePlanId = result.id_rencana;

        // Menyimpan seluruh data rencana
        currentPlan = result;

        // Menyimpan ID rencana ke localStorage browser
        localStorage.setItem("hidrasiku_active_plan", activePlanId);


        // Menampilkan notifikasi keberhasilan
        showNotification(
            "Rencana hidrasi berhasil dibuat!",
            "success"
        );


        // Mengambil detail rencana dan progres terbaru
        await loadPlanData();

    } catch (error) {

        // Menampilkan kesalahan pada console browser
        console.error("Kesalahan:", error);

        // Menampilkan pesan kesalahan kepada pengguna
        showNotification(
            error.message.includes("Failed to fetch")
                ? "Tidak dapat terhubung ke server. Pastikan backend FastAPI berjalan."
                : error.message,
            "error"
        );

    } finally {

        // Mengaktifkan kembali tombol setelah proses selesai
        submitButton.disabled = false;

        submitButton.innerHTML =
            '<i class="bi bi-droplet-fill me-2"></i> Hitung Kebutuhan Hidrasi';
    }
});


// ==========================================
// MENGAMBIL DETAIL RENCANA DAN PROGRES
// ==========================================

async function loadPlanData() {

    // Memeriksa apakah ID rencana tersedia
    if (!activePlanId) {
        return;
    }


    // ==========================================
    // MENGAMBIL DATA DARI DUA ENDPOINT API
    // ==========================================

    const [detailResponse, progressResponse] = await Promise.all([

        // Mengambil detail rencana hidrasi
        fetch(`${API_URL}/api/hidrasi/rencana/${activePlanId}`),

        // Mengambil progres konsumsi air
        fetch(`${API_URL}/api/hidrasi/progress/${activePlanId}`)
    ]);


    // Mengubah respons API menjadi JSON
    const detail = await detailResponse.json();

    const progress = await progressResponse.json();


    // ==========================================
    // VALIDASI RESPONS API
    // ==========================================

    if (!detailResponse.ok) {

        throw new Error(
            detail.detail || "Gagal mengambil detail rencana."
        );
    }

    if (!progressResponse.ok) {

        throw new Error(
            progress.detail || "Gagal mengambil progres hidrasi."
        );
    }


    // ==========================================
    // MEMPERBARUI DATA DASHBOARD
    // ==========================================

    // Menyimpan data detail rencana
    currentPlan = detail;

    // Memperbarui informasi progres pada dashboard
    updateDashboard(progress);


    // ==========================================
    // MENAMPILKAN JADWAL MINUM
    // ==========================================

    // Mengambil daftar jadwal dari respons backend
    const schedule =
        detail.jadwal ||
        detail.jadwal_minum ||
        [];

    // Menampilkan jadwal minum pada dashboard
    renderSchedule(schedule);
}



// ==========================================
// MEMULIHKAN RENCANA HIDRASI
// ==========================================

async function restoreActivePlan() {

    // Mengambil ID rencana yang tersimpan di browser
    const savedPlanId = localStorage.getItem("hidrasiku_active_plan");

    // Memeriksa apakah ID rencana tersedia
    if (!savedPlanId) {
        return;
    }

    // Mengaktifkan kembali ID rencana
    activePlanId = savedPlanId;

    try {

        // Mengambil kembali detail rencana dan progres dari backend
        await loadPlanData();

        // Menampilkan notifikasi pemulihan
        showNotification(
            "Rencana hidrasi sebelumnya berhasil dipulihkan!",
            "success"
        );

    } catch (error) {

        // Menampilkan kesalahan pada console browser
        console.error("Gagal memulihkan rencana:", error);

        // Menghapus ID jika rencana tidak ditemukan di backend
        if (error.message.includes("404")) {
            localStorage.removeItem("hidrasiku_active_plan");
            activePlanId = null;
        }
    }
}


// ==========================================
// INISIALISASI APLIKASI
// ==========================================

// Menampilkan tanggal hari ini
showCurrentDate();

// Memulihkan rencana hidrasi ketika halaman dibuka
restoreActivePlan();

