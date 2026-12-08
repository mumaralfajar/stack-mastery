// @ts-check
// Bahasa Indonesia — teks visualisasi di js/viz.js.
const dict = {
  'Buy now': 'Beli sekarang',
  'Widget': 'Widget',
  '← Back': '← Kembali', 'Next →': 'Lanjut →',
  'Step {i} of {n}': 'Langkah {i} dari {n}',
  'Full stack': 'Full stack',

  // stack & heap
  'Stack and heap': 'Stack dan heap',
  'Step through six lines and watch what is copied: a value, or a reference to a shared object.': 'Telusuri enam baris kode dan perhatikan apa yang disalin: sebuah value, atau reference ke object yang sama.',
  'a is a value type: the variable’s slot holds the number 5 itself.': 'a adalah value type: slot variabelnya langsung menyimpan angka 5 itu sendiri.',
  'Assignment copies the VALUE. b gets its own independent 5.': 'Assignment menyalin VALUE-nya. b mendapat angka 5 miliknya sendiri, terpisah dari a.',
  'Changing b does not touch a. Two separate boxes.': 'Mengubah b tidak menyentuh a. Dua kotak yang terpisah.',
  'new Person(...) creates an object on the heap. p1 holds a reference (an address) to it, not the object.': 'new Person(...) membuat object di heap. p1 menyimpan reference (alamat) ke object itu, bukan object-nya.',
  'Assignment copies the REFERENCE. p1 and p2 now point to the same single object.': 'Assignment menyalin REFERENCE-nya. Sekarang p1 dan p2 menunjuk ke satu object yang sama.',
  'Changing the object through p2 updates what p1 sees, because both point to one Person. p1.Name is now "Budi".': 'Perubahan lewat p2 langsung terlihat lewat p1 karena object Person-nya memang satu. p1.Name sekarang "Budi".',
  'empty': 'kosong',
  'Stack (local variables)': 'Stack (variabel lokal)',
  'Heap (objects)': 'Heap (object)',

  // async
  'Async timeline': 'Timeline async',
  'Three I/O calls take 1.0 s, 1.5 s and 0.8 s. Compare blocking, awaiting one by one, and awaiting all together.': 'Tiga pemanggilan I/O butuh 1,0 detik, 1,5 detik, dan 0,8 detik. Bandingkan antara blocking, await satu per satu, dan await semuanya sekaligus.',
  '.Result (blocking)': '.Result (blocking)',
  'await one by one': 'await satu per satu',
  'Total 3.3 s, with the thread BLOCKED the whole time so it serves nobody else. Under load this starves the thread pool.': 'Total 3,3 detik, sementara thread TER-BLOCK penuh tanpa bisa melayani request lain. Saat beban tinggi, thread pool akan kehabisan thread.',
  'Total stays 3.3 s, yet the thread stays free between awaits and can handle other requests meanwhile.': 'Total tetap 3,3 detik, tapi thread tetap bebas di sela-sela await dan bisa melayani request lain.',
  'All three calls run concurrently. Total equals the slowest call (1.5 s), while the thread stays free during I/O.': 'Ketiga panggilan berjalan paralel. Totalnya mengikuti yang paling lambat (1,5 detik), dan thread tetap bebas selama I/O.',
  'Red = thread blocked · solid = thread working · green = I/O in flight, no thread used · full width = 3.3 s': 'Merah = thread ter-block · solid = thread bekerja · hijau = I/O sedang berjalan, tanpa memakai thread · lebar penuh = 3,3 detik',

  // linq
  'LINQ pipeline': 'Pipeline LINQ',
  'Toggle operators and follow each item through the chain. Struck-out items were dropped at that stage.': 'Nyalakan atau matikan operator, lalu ikuti perjalanan tiap item di sepanjang chain. Item yang dicoret berarti dibuang di tahap itu.',
  '.ToList()  ← runs here': '.ToList()  ← dieksekusi di sini',
  'Deferred execution: the chain only builds a recipe. Nothing runs until enumeration starts at ToList().': 'Deferred execution: chain cuma merangkai resep. Belum ada item yang diproses sampai enumerasi dimulai oleh ToList().',

  // middleware
  'Middleware pipeline': 'Pipeline middleware',
  'Send a request and watch it travel in through each middleware and back out in reverse. Try it without a token, or with a failing endpoint.': 'Kirim sebuah request dan lihat ia masuk melewati tiap middleware lalu keluar lagi dengan urutan terbalik. Coba juga tanpa token, atau dengan endpoint yang gagal.',
  'catches errors': 'menangkap error', 'forces HTTPS': 'memaksa HTTPS', 'picks endpoint': 'memilih endpoint',
  'who are you?': 'kamu siapa?', 'allowed?': 'boleh akses?', 'your code': 'kodemu',
  'Press “Send request”.': 'Tekan “Kirim request”.',
  'Request has a valid token': 'Request membawa token yang valid',
  'Endpoint throws an exception': 'Endpoint memicu exception',
  'Request travelling…': 'Request sedang berjalan…',
  '→ Authentication: token valid, user = ana': '→ Authentication: token valid, user = ana',
  '→ Authentication: no token, user = anonymous': '→ Authentication: tanpa token, user = anonymous',
  '✗ Authorization: not authenticated → 401. SHORT-CIRCUIT: next() is never called': '✗ Authorization: belum terautentikasi → 401. SHORT-CIRCUIT: next() tidak pernah dipanggil',
  '✗ Endpoint throws InvalidOperationException': '✗ Endpoint memicu InvalidOperationException',
  '✓ Endpoint runs → 200 OK': '✓ Endpoint dijalankan → 200 OK',
  '  exception passes up through {name}': '  exception naik melewati {name}',
  '← ExceptionHandler catches it → 500 ProblemDetails': '← ExceptionHandler menangkapnya → 500 ProblemDetails',
  '← {name} (code after next())': '← {name} (kode setelah next())',
  'The endpoint never ran because authorization short-circuited the pipeline.': 'Endpoint-nya tidak pernah jalan karena authorization langsung memutus pipeline.',
  'Only the outermost middleware could catch the exception, which is why it must come first.': 'Cuma middleware paling luar yang bisa menangkap exception itu, jadi harus dipasang paling awal.',
  'In through six stages, back out through the same stages in reverse.': 'Masuk lewat enam tahap, keluar lewat tahap yang sama dengan urutan terbalik.',
  'Send request': 'Kirim request',

  // DI
  'Service lifetimes': 'Service lifetime',
  'Each request resolves every service twice: once in the endpoint and once inside a dependency. Compare the instance IDs.': 'Tiap request me-resolve tiap service dua kali: sekali di endpoint dan sekali di dependency. Bandingkan ID instance-nya.',
  'Send a few requests. Same colour = same object instance.': 'Kirim beberapa request. Warna sama = instance object yang sama.',
  'Request': 'Request',
  'Singleton: one instance forever. Scoped: one per request, shared within it. Transient: a new one every single time it is asked for.': 'Singleton: satu instance selamanya. Scoped: satu per request, dipakai bersama di dalam request itu. Transient: instance baru setiap kali diminta.',
  'Restart app': 'Restart aplikasi',
  'App restarted with a fresh singleton ({id}). Send requests to compare with earlier runs.': 'Aplikasi baru restart dengan singleton baru ({id}). Kirim request lagi untuk membandingkannya dengan hasil tadi.',

  // joins
  'JOIN explorer': 'JOIN explorer',
  'Dewi has no orders, and order 105 has no customer. Switch join types and see which rows survive.': 'Dewi tidak punya order, dan order 105 tidak punya customer. Ganti jenis join dan lihat baris mana yang bertahan.',
  'Only pairs that match on both sides. Dewi and order 105 disappear.': 'Hanya pasangan yang cocok di kedua sisi. Dewi dan order 105 hilang.',
  'Every customer is kept. Dewi appears once with NULL order columns.': 'Semua customer dipertahankan. Dewi muncul sekali dengan kolom order berisi NULL.',
  'Every order is kept. Order 105 appears with NULL customer columns.': 'Semua order dipertahankan. Order 105 muncul dengan kolom customer berisi NULL.',
  'Everything from both sides, padding unmatched rows with NULL.': 'Semua baris dari kedua sisi, dengan baris tanpa pasangan diisi NULL.',
  'No join condition: every customer pairs with every order (4 × 5 = 20 rows).': 'Tanpa kondisi join: setiap customer dipasangkan dengan setiap order (4 × 5 = 20 baris).',
  'Result: {n} rows': 'Hasil: {n} baris',

  // sql order
  'Query execution order': 'Urutan eksekusi query',
  'A query is written SELECT-first but evaluated FROM-first. Step through the logical order and watch the rows change.': 'Query ditulis mulai dari SELECT, tapi dievaluasi mulai dari FROM. Telusuri urutan logisnya dan perhatikan baris-barisnya berubah.',
  'rows in group (amount)': 'baris dalam group (amount)',
  '1. FROM: start with every row of the source table (7 rows).': '1. FROM: mulai dari semua baris tabel sumber (7 baris).',
  '2. WHERE: filter individual rows. The cancelled order drops out before any grouping.': '2. WHERE: saring baris satu per satu. Order yang dibatalkan terbuang sebelum dikelompokkan.',
  '3. GROUP BY: collapse the remaining 6 rows into 4 groups, one per customer.': '3. GROUP BY: gabungkan 6 baris tersisa menjadi 4 grup, satu per customer.',
  '4. HAVING: filter whole groups using aggregates. Budi (20) and Dewi (40) drop out.': '4. HAVING: saring per grup memakai aggregate. Budi (20) dan Dewi (40) gugur.',
  "5. SELECT: output columns and the 'total' alias are computed here, so WHERE can't see it.": "5. SELECT: kolom output dan alias 'total' baru dibuat di sini, jadi WHERE belum bisa melihatnya.",
  "6. ORDER BY: sorting runs after SELECT, so using the 'total' alias works.": "6. ORDER BY: pengurutan jalan sesudah SELECT, jadi memakai alias 'total' bisa dilakukan.",
  '7. LIMIT: cut the sorted result down to the first row.': '7. LIMIT: potong hasil terurut sampai baris pertama saja.',

  // index
  'Scan vs index seek': 'Scan vs index seek',
  'Find one id among 24 rows: reading every row in storage order, or halving a sorted index each step.': 'Cari satu id di antara 24 baris: dengan membaca tiap baris sesuai urutan penyimpanan, atau dengan membagi dua index yang terurut di tiap langkah.',
  'Target id': 'Id yang dicari',
  'Pick a target and press Find.': 'Pilih id yang dicari lalu tekan Cari.',
  'id = {v}': 'id = {v}',
  'Find': 'Cari',
  "Scan read {a} rows, while the index took {b} comparisons. Across 1,000,000 rows, a scan reads up to 1,000,000 while a seek takes about 20. That's O(n) versus O(log n).": 'Scan membaca {a} baris, sedangkan index hanya perlu {b} perbandingan. Untuk 1.000.000 baris, scan membaca sampai 1.000.000 baris sementara seek cukup sekitar 20 kali. Itulah bedanya O(n) dan O(log n).',
  'Table scan (storage order) · rows read: ': 'Table scan (urutan penyimpanan) · baris dibaca: ',
  'Index seek (sorted keys) · comparisons: ': 'Index seek (key terurut) · perbandingan: ',

  // rerender
  'Re-render explorer': 'Re-render explorer',
  'Click a component to change its state. Everything that flashes re-rendered. Then switch on memo and try again.': 'Klik sebuah komponen untuk mengubah state-nya. Semua yang berkedip berarti di-render ulang. Lalu nyalakan memo dan coba lagi.',
  'Click any component.': 'Klik komponen mana saja.',
  'Wrap child components in memo (props unchanged)': 'Bungkus komponen child dengan memo (props tidak berubah)',
  'renders:': 'render:',
  'setState in {name} → {n} components re-rendered': 'setState di {name} → {n} komponen di-render ulang',
  'setState in {name} → {n} component re-rendered': 'setState di {name} → {n} komponen di-render ulang',
  '. {n} skipped by memo because their props stayed the same.': '. {n} dilewati oleh memo karena props-nya tetap sama.',
  '. That includes the component and its whole subtree, even with identical child props.': '. Itu mencakup komponen tersebut beserta seluruh subtree-nya, meski props child-nya sama persis.',
  '. Parents and siblings are never affected.': '. Parent dan sibling tidak pernah terpengaruh.',
  'Reset counts': 'Reset hitungan',
  'App contains Header, TodoList and Footer. TodoList contains the three TodoItems.': 'App berisi Header, TodoList, dan Footer. TodoList berisi tiga TodoItem.',
  'Pass new inline onClick={() => ...} prop': 'Kirim prop inline onClick={() => ...} baru',
  ". Memo didn't skip children because inline () => {} creates a new function each render.": '. Memo tidak melewati child karena fungsi inline () => {} membuat referensi baru tiap render.',
  'Trace item-by-item pull': 'Lacak penarikan item satu per satu',
  'OrderBy must buffer and inspect every item before yielding the smallest one.': 'OrderBy harus menampung dan memeriksa semua item dulu sebelum mengeluarkan item terkecil.',
  'Lazy iterator inspected {i} of {n} source items and stopped once {k} matched.': 'Iterator malas memeriksa {i} dari {n} item sumber dan berhenti begitu {k} item cocok.',

  // journey
  'One click through the whole stack': 'Satu klik melewati seluruh stack',
  'Follow “Add product” from the button in React to a row in SQL and back. Each hop shows how a request crosses a React, ASP.NET Core, EF Core, and SQL stack.': 'Ikuti alur "Add product" dari tombol di React ke satu baris SQL sampai balik lagi. Tiap langkah memperlihatkan cara request melintasi stack React, ASP.NET Core, EF Core, dan SQL.',
  'The user clicks Add. The onClick handler runs and calls the mutation with { name, price }.': 'User mengklik Add. Handler onClick berjalan dan memanggil mutation dengan { name, price }.',
  'fetch() sends POST /api/products with a JSON body and the auth cookie or token in the headers.': 'fetch() mengirim POST /api/products dengan body JSON serta cookie atau token auth di header.',
  'The web server accepts the connection, parses the HTTP request and creates an HttpContext.': 'Web server menerima koneksi, mem-parsing HTTP request, dan membuat HttpContext.',
  'The request passes exception handling, routing, authentication, and authorization in that order.': 'Request melewati exception handling, routing, authentication, dan authorization sesuai urutan itu.',
  'Model binding turns JSON into a CreateProductRequest and validates it, returning 400 on bad input.': 'Model binding mengubah JSON jadi CreateProductRequest lalu memvalidasinya, dan membalas 400 bila datanya salah.',
  'The container supplies a scoped DbContext and services. Your async handler awaits each step, freeing the thread during I/O.': 'Container menyediakan DbContext scoped dan service lainnya. Handler async-mu meng-await tiap langkah agar thread tidak tertahan saat I/O.',
  'db.Products.Add(entity) tracks the entity so SaveChangesAsync sends a parameterized INSERT.': 'db.Products.Add(entity) menandai entity tersebut agar SaveChangesAsync mengirim query INSERT berparameter.',
  'The database checks constraints, writes the row, updates indexes and commits the transaction. The new id is returned.': 'Database mengecek constraint, menulis barisnya, meng-update index, lalu meng-commit transaction. Id yang baru dikembalikan.',
  '201 Created with the JSON body travels back out through the middleware in reverse order.': '201 Created beserta body JSON berjalan keluar melewati middleware dengan urutan terbalik.',
  'Mutation success invalidates the query cache, triggering a refetch so React updates state and patches the DOM.': 'Mutasi yang berhasil menghapus cache query, memicu fetch ulang supaya React memperbarui state dan DOM.'
};

export default dict;
