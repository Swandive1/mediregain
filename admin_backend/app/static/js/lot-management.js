// Lot Management JavaScript
// Global variables
let currentLotId = null;
let selectedTab = 'pending';
let selectedProduct = null;
let allProducts = [];

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the lot management system
    initializeLotManagement();
});

// Mock data for demonstration - based on real lot data structure
const mockLots = {
    pending: [
        {
            id: 1,
            lotNo: '20200601004',
            itemNo: '6014201',
            itemDesc: 'Andningssystem',
            expirationDate: '2025-08-30',
            expStockGroup: '1-5 months',
            expValueOnHand: 219546,
            expQuantityOnHand: 10500,
            productManager: 'Anna Holmgren',
            itemVendor: '287528 - Hsiner Co., LTD.',
            costPerUnit: 20.91,
            markup: 30,
            salePrice: 27.18,
            qtyAvailable: 10500,
            qtyReserved: 0,
            realizedRevenue: 39000,
            potentialRevenue: 234000,
            status: 'pending'
        },
        {
            id: 2,
            lotNo: '20201012042',
            itemNo: '6014201',
            itemDesc: 'Andningssystem',
            expirationDate: '2025-11-30',
            expStockGroup: '1-5 months',
            expValueOnHand: 198307,
            expQuantityOnHand: 9960,
            productManager: 'Anna Holmgren',
            itemVendor: '287528 - Hsiner Co., LTD.',
            costPerUnit: 19.91,
            markup: 25,
            salePrice: 24.89,
            qtyAvailable: 9960,
            qtyReserved: 0,
            realizedRevenue: 35000,
            potentialRevenue: 198000,
            status: 'pending'
        },
        {
            id: 3,
            lotNo: '220803',
            itemNo: '60702207',
            itemDesc: 'Skumförband med silikon',
            expirationDate: '2025-08-14',
            expStockGroup: '1-5 months',
            expValueOnHand: 167875,
            expQuantityOnHand: 2690,
            productManager: 'Anna Holmgren',
            itemVendor: '100070 - Shanghai Iso Medical Products Co. Ltd',
            costPerUnit: 62.41,
            markup: 35,
            salePrice: 84.25,
            qtyAvailable: 2690,
            qtyReserved: 0,
            realizedRevenue: 45000,
            potentialRevenue: 168000,
            status: 'pending'
        }
    ],
    missing: [
        {
            id: 4,
            lotNo: 'CNU308',
            itemNo: '200128',
            itemDesc: 'Förkläde',
            expirationDate: '2025-06-21',
            expStockGroup: 'Expired',
            expValueOnHand: 155136,
            expQuantityOnHand: 121200,
            productManager: 'Helena Larsson',
            itemVendor: '380745 - Crown Name (WH) United Co.,Ltd',
            qtyAvailable: 121200,
            qtyReserved: 0,
            realizedRevenue: 0,
            potentialRevenue: 155136,
            status: 'missing'
        },
        {
            id: 5,
            lotNo: 'SHF220164S',
            itemNo: 'EFRY0030',
            itemDesc: 'Matningsset förlängt ENFit',
            expirationDate: '2025-08-21',
            expStockGroup: '1-5 months',
            expValueOnHand: 106906,
            expQuantityOnHand: 4000,
            productManager: 'Peter Stenberg',
            itemVendor: '380910 - Shin-Etsu Polymer Europe B.V.',
            qtyAvailable: 4000,
            qtyReserved: 0,
            realizedRevenue: 0,
            potentialRevenue: 106906,
            status: 'missing'
        }
    ],
    live: [
        {
            id: 6,
            lotNo: 'SHF220163S',
            itemNo: 'EFRS0030',
            itemDesc: 'Matningsset förlängt ENFit',
            expirationDate: '2025-08-14',
            expStockGroup: '1-5 months',
            expValueOnHand: 102452,
            expQuantityOnHand: 4000,
            productManager: 'Peter Stenberg',
            itemVendor: '380910 - Shin-Etsu Polymer Europe B.V.',
            costPerUnit: 25.61,
            markup: 30,
            salePrice: 33.29,
            qtyAvailable: 4000,
            qtyReserved: 0,
            realizedRevenue: 50000,
            potentialRevenue: 102452,
            status: 'active'
        }
    ],
    inactive: [
        {
            id: 7,
            lotNo: 'EXPIRED001',
            itemNo: 'OLD001',
            itemDesc: 'Expired Test Product',
            expirationDate: '2024-01-15',
            expStockGroup: 'Expired',
            expValueOnHand: 0,
            expQuantityOnHand: 0,
            productManager: 'Test Manager',
            itemVendor: 'Test Vendor',
            costPerUnit: 0,
            markup: 0,
            salePrice: 0,
            qtyAvailable: 0,
            qtyReserved: 0,
            realizedRevenue: 0,
            potentialRevenue: 0,
            status: 'inactive'
        }
    ]
};

// Mock product data for linking
const mockProducts = [
    { 
        id: 1, 
        name: 'Andningssystem', 
        sku: '6014201', 
        category: 'Respiratory Equipment',
        description: 'High-quality respiratory system for medical use with advanced filtration technology.',
        image_url: 'https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 2, 
        name: 'Skumförband med silikon', 
        sku: '60702207', 
        category: 'Bandages',
        description: 'Silicone foam bandage for wound care and protection with excellent adhesion.',
        image_url: 'https://images.unsplash.com/photo-1551601651-2a8555f1a136?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 3, 
        name: 'Förkläde', 
        sku: '200128', 
        category: 'Protective Equipment',
        description: 'Protective apron for medical professionals with waterproof material.',
        image_url: 'https://images.unsplash.com/photo-1582750433449-648ed127bb54?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 4, 
        name: 'Matningsset förlängt ENFit', 
        sku: 'EFRY0030', 
        category: 'Feeding Systems',
        description: 'Extended feeding set with ENFit connector for safe enteral nutrition.',
        image_url: 'https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 5, 
        name: 'Matningsset förlängt ENFit', 
        sku: 'EFRS0030', 
        category: 'Feeding Systems',
        description: 'Extended feeding set with ENFit connector for safe enteral nutrition.',
        image_url: 'https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 6, 
        name: 'Surgical Gloves', 
        sku: 'SG001', 
        category: 'Protective Equipment',
        description: 'Sterile surgical gloves for medical procedures with powder-free latex.',
        image_url: 'https://images.unsplash.com/photo-1582750433449-648ed127bb54?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 7, 
        name: 'Face Mask', 
        sku: 'FM002', 
        category: 'Protective Equipment',
        description: 'Medical-grade face mask with 3-layer protection and comfortable fit.',
        image_url: 'https://images.unsplash.com/photo-1582750433449-648ed127bb54?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 8, 
        name: 'Syringe 10ml', 
        sku: 'SYR10', 
        category: 'Medical Devices',
        description: 'Disposable 10ml syringe with Luer lock for precise medication delivery.',
        image_url: 'https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 9, 
        name: 'Catheter', 
        sku: 'CAT001', 
        category: 'Medical Devices',
        description: 'Sterile urinary catheter with smooth surface for patient comfort.',
        image_url: 'https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=48&h=48&fit=crop&crop=center'
    },
    { 
        id: 10, 
        name: 'Bandage Roll', 
        sku: 'BR001', 
        category: 'Bandages',
        description: 'Elastic bandage roll for compression and support with self-adhesive properties.',
        image_url: 'https://images.unsplash.com/photo-1551601651-2a8555f1a136?w=48&h=48&fit=crop&crop=center'
    }
];

let currentTab = 'live';
let selectedLots = new Set();

function initializeLotManagement() {
    setupEventListeners();
    loadTabCounts();
    loadTabContent(currentTab);
}

function setupEventListeners() {
    // Tab navigation
    document.querySelectorAll('.ds-tab-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const tab = e.currentTarget.dataset.tab;
            switchTab(tab);
        });
    });

    // Search functionality
    const searchInput = document.getElementById('search-input');
    const searchClear = document.getElementById('search-clear');
    
    if (searchInput) {
        searchInput.addEventListener('input', debounce(handleSearch, 300));
    }
    if (searchClear) {
        searchClear.addEventListener('click', clearSearch);
    }

    // Filter functionality
    const statusFilter = document.getElementById('status-filter');
    const expiryFilter = document.getElementById('expiry-filter');
    
    if (statusFilter) {
        statusFilter.addEventListener('change', handleFilter);
    }
    if (expiryFilter) {
        expiryFilter.addEventListener('change', handleFilter);
    }

    // Action buttons
    const activateBtn = document.getElementById('activate-selected');
    const exportBtn = document.getElementById('export-btn');
    const addLotBtn = document.getElementById('add-lot-btn');
    
    if (activateBtn) {
        activateBtn.addEventListener('click', activateSelectedLots);
    }
    if (exportBtn) {
        exportBtn.addEventListener('click', exportLots);
    }
    if (addLotBtn) {
        addLotBtn.addEventListener('click', openAddLotModal);
    }
}

function switchTab(tab) {
    // Update tab buttons
    document.querySelectorAll('.ds-tab-btn').forEach(btn => {
        btn.classList.remove('ds-tab-btn--active');
    });
    document.querySelector(`[data-tab="${tab}"]`).classList.add('ds-tab-btn--active');

    // Update tab content
    document.querySelectorAll('.ds-tab-pane').forEach(pane => {
        pane.classList.remove('ds-tab-pane--active');
    });
    document.getElementById(`${tab}-tab`).classList.add('ds-tab-pane--active');

    currentTab = tab;
    selectedLots.clear();
    loadTabContent(tab);
}

function loadTabContent(tab) {
    const tbody = document.getElementById(`${tab}-tbody`);
    const data = mockLots[tab] || [];

    if (!tbody) return;

    tbody.innerHTML = '';

    if (data.length === 0) {
        const colCount = document.querySelector(`#${tab}-table thead tr:last-child`).children.length;
        tbody.innerHTML = `<tr class="ds-table__row"><td class="ds-table__cell" colspan="${colCount}" style="text-align:center; padding:40px; color:#666;">No lots found</td></tr>`;
        return;
    }

    data.forEach(lot => {
        const row = createLotRow(lot, tab);
        tbody.appendChild(row);
    });

    setupCheckboxLogic(tab);
    updateActivateButton();
}

function createLotRow(lot, tab) {
    const row = document.createElement('tr');
    row.className = 'ds-table__row';
    row.dataset.lotId = lot.id;

    switch(tab) {
        case 'pending':
            row.innerHTML = createPendingRow(lot);
            break;
        case 'missing':
            row.innerHTML = createMissingRow(lot);
            break;
        case 'live':
        case 'inactive':
            row.innerHTML = createLiveInactiveRow(lot, tab);
            break;
    }

    return row;
}

function createPendingRow(lot) {
    return `
        <td class="ds-table__cell ds-table__cell--kind-checkbox">
            <label class="ds-checkbox">
                <input type="checkbox" class="row-checkbox" data-lot-id="${lot.id}">
                <span class="ds-checkbox__box"></span>
            </label>
        </td>
        <td class="ds-table__cell">${lot.lotNo}</td>
        <td class="ds-table__cell">${lot.itemNo}</td>
        <td class="ds-table__cell">${lot.itemDesc}</td>
        <td class="ds-table__cell">${lot.expStockGroup}</td>
        <td class="ds-table__cell">${formatCurrency(lot.realizedRevenue || 0)} / ${formatCurrency(lot.potentialRevenue || 0)}</td>
        <td class="ds-table__cell">${lot.expQuantityOnHand.toLocaleString()} / ${lot.qtyAvailable || lot.expQuantityOnHand} / ${lot.qtyReserved || 0}</td>
        <td class="ds-table__cell">${formatCurrency(lot.salePrice)}</td>
        <td class="ds-table__cell">
            <span class="status-badge status-pending">Pending</span>
        </td>
        <td class="ds-table__cell ds-table__cell--kind-action">
            <div class="ds-table__actions">
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="previewLot(${lot.id})" title="View">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                        <circle cx="12" cy="12" r="3"></circle>
                    </svg>
                </button>
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="editLot(${lot.id})" title="Edit">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M7 7h-1a2 2 0 0 0 -2 2v9a2 2 0 0 0 2 2h9a2 2 0 0 0 2 -2v-1" />
                        <path d="M20.385 6.585a2.1 2.1 0 0 0 -2.97 -2.97l-8.415 8.385v3h3l8.385 -8.415z" />
                        <path d="M16 5l3 3" />
                    </svg>
                </button>
            </div>
        </td>
    `;
}

function createMissingRow(lot) {
    return `
        <td class="ds-table__cell ds-table__cell--kind-checkbox">
            <label class="ds-checkbox">
                <input type="checkbox" class="row-checkbox" data-lot-id="${lot.id}">
                <span class="ds-checkbox__box"></span>
            </label>
        </td>
        <td class="ds-table__cell">${lot.lotNo}</td>
        <td class="ds-table__cell"><span class="missing-item-no">${lot.itemNo}</span></td>
        <td class="ds-table__cell">${lot.itemDesc}</td>
        <td class="ds-table__cell">${lot.expStockGroup}</td>
        <td class="ds-table__cell">${formatCurrency(lot.realizedRevenue || 0)} / ${formatCurrency(lot.potentialRevenue || 0)}</td>
        <td class="ds-table__cell">${lot.expQuantityOnHand.toLocaleString()} / ${lot.qtyAvailable || lot.expQuantityOnHand} / ${lot.qtyReserved || 0}</td>
        <td class="ds-table__cell">${formatCurrency(lot.salePrice)}</td>
        <td class="ds-table__cell">
            <span class="status-badge status-missing" title="Product is missing - create a connection to existing product or create a new one">Incomplete</span>
        </td>
        <td class="ds-table__cell ds-table__cell--kind-action">
            <div class="ds-table__actions">
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="previewLot(${lot.id})" title="View">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                        <circle cx="12" cy="12" r="3"></circle>
                    </svg>
                </button>
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="editLot(${lot.id})" title="Edit">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M7 7h-1a2 2 0 0 0 -2 2v9a2 2 0 0 0 2 2h9a2 2 0 0 0 2 -2v-1" />
                        <path d="M20.385 6.585a2.1 2.1 0 0 0 -2.97 -2.97l-8.415 8.385v3h3l8.385 -8.415z" />
                        <path d="M16 5l3 3" />
                    </svg>
                </button>
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="openLinkProductModal(${lot.id})" title="Link to Existing">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path stroke="none" d="M0 0h24v24H0z" fill="none"/>
                        <path d="M9 15l6 -6" />
                        <path d="M11 6l.463 -.536a5 5 0 0 1 7.071 7.072l-.534 .464" />
                        <path d="M13 18l-.397 .534a5.068 5.068 0 0 1 -7.127 0a4.972 4.972 0 0 1 0 -7.071l.524 -.463" />
                    </svg>
                </button>
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="openCreateProductModal(${lot.id})" title="Create New">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path stroke="none" d="M0 0h24v24H0z" fill="none"/>
                        <path d="M14 3v4a1 1 0 0 0 1 1h4" />
                        <path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2z" />
                        <path d="M12 11l0 6" />
                        <path d="M9 14l6 0" />
                    </svg>
                </button>
            </div>
        </td>
    `;
}

function createLiveInactiveRow(lot, tab) {
    const statusToggle = tab === 'live' ? 
        `<label class="toggle-switch">
            <input type="checkbox" ${lot.status === 'active' ? 'checked' : ''} onchange="toggleLotStatus(${lot.id})">
            <span class="toggle-slider"></span>
        </label>` : 
        `<label class="toggle-switch toggle-switch-red">
            <input type="checkbox" ${lot.status === 'active' ? 'checked' : ''} onchange="toggleLotStatus(${lot.id})">
            <span class="toggle-slider"></span>
        </label>`;

    return `
        <td class="ds-table__cell ds-table__cell--kind-checkbox">
            <label class="ds-checkbox">
                <input type="checkbox" class="row-checkbox" data-lot-id="${lot.id}">
                <span class="ds-checkbox__box"></span>
            </label>
        </td>
        <td class="ds-table__cell">${lot.lotNo}</td>
        <td class="ds-table__cell">${lot.itemNo}</td>
        <td class="ds-table__cell">${lot.itemDesc}</td>
        <td class="ds-table__cell">${lot.expStockGroup}</td>
        <td class="ds-table__cell">${formatCurrency(lot.realizedRevenue || 0)} / ${formatCurrency(lot.potentialRevenue || 0)}</td>
        <td class="ds-table__cell">${lot.expQuantityOnHand.toLocaleString()} / ${lot.qtyAvailable.toLocaleString()} / ${lot.qtyReserved.toLocaleString()}</td>
        <td class="ds-table__cell">${formatCurrency(lot.salePrice)}</td>
        <td class="ds-table__cell">${statusToggle}</td>
        <td class="ds-table__cell ds-table__cell--kind-action">
            <div class="ds-table__actions">
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="previewLot(${lot.id})" title="View">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                        <circle cx="12" cy="12" r="3"></circle>
                    </svg>
                </button>
                <button class="ds-btn ds-btn--icon ds-btn--variant-ghost" onclick="editLot(${lot.id})" title="Edit">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M7 7h-1a2 2 0 0 0 -2 2v9a2 2 0 0 0 2 2h9a2 2 0 0 0 2 -2v-1" />
                        <path d="M20.385 6.585a2.1 2.1 0 0 0 -2.97 -2.97l-8.415 8.385v3h3l8.385 -8.415z" />
                        <path d="M16 5l3 3" />
                    </svg>
                </button>
            </div>
        </td>
    `;
}

function setupCheckboxLogic(tab) {
    const selectAllCheckbox = document.getElementById(`select-all-${tab}`);
    const rowCheckboxes = document.querySelectorAll(`#${tab}-tbody .row-checkbox`);

    if (!selectAllCheckbox) return;

    selectAllCheckbox.addEventListener('change', (e) => {
        rowCheckboxes.forEach(checkbox => {
            checkbox.checked = e.target.checked;
            const lotId = parseInt(checkbox.dataset.lotId);
            if (e.target.checked) {
                selectedLots.add(lotId);
            } else {
                selectedLots.delete(lotId);
            }
        });
        updateActivateButton();
    });

    rowCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', (e) => {
            const lotId = parseInt(checkbox.dataset.lotId);
            if (e.target.checked) {
                selectedLots.add(lotId);
            } else {
                selectedLots.delete(lotId);
            }
            updateSelectAllState(tab);
            updateActivateButton();
        });
    });
}

function updateSelectAllState(tab) {
    const selectAllCheckbox = document.getElementById(`select-all-${tab}`);
    const rowCheckboxes = document.querySelectorAll(`#${tab}-tbody .row-checkbox`);
    const checkedCount = document.querySelectorAll(`#${tab}-tbody .row-checkbox:checked`).length;

    if (!selectAllCheckbox) return;

    if (checkedCount === 0) {
        selectAllCheckbox.checked = false;
        selectAllCheckbox.indeterminate = false;
    } else if (checkedCount === rowCheckboxes.length) {
        selectAllCheckbox.checked = true;
        selectAllCheckbox.indeterminate = false;
    } else {
        selectAllCheckbox.checked = false;
        selectAllCheckbox.indeterminate = true;
    }
}

function updateActivateButton() {
    const activateBtn = document.getElementById('activate-selected');
    if (!activateBtn) return;

    if (currentTab === 'pending' && selectedLots.size > 0) {
        activateBtn.disabled = false;
        activateBtn.textContent = `Publish Selected (${selectedLots.size})`;
    } else {
        activateBtn.disabled = true;
        activateBtn.textContent = 'Publish Selected';
    }
}

function previewLot(lotId) {
    // Find the lot in any of the arrays
    let lot = null;
    for (const status in mockLots) {
        if (Array.isArray(mockLots[status])) {
            lot = mockLots[status].find(l => l.id === lotId);
            if (lot) break;
        }
    }
    
    if (!lot) return;

    // Create a simple alert for now - this could be replaced with a modal
    alert(`Preview Lot: ${lot.lotNo}\nItem: ${lot.itemNo} - ${lot.itemDesc}\nStock Group: ${lot.expStockGroup}\nValue: ${formatCurrency(lot.expValueOnHand)}\nQuantity: ${lot.expQuantityOnHand.toLocaleString()}\nSale Price: ${formatCurrency(lot.salePrice)}`);
}

function loadTabCounts() {
    const pendingCount = document.getElementById('pending-count');
    const missingCount = document.getElementById('missing-count');
    const liveCount = document.getElementById('live-count');
    const inactiveCount = document.getElementById('inactive-count');

    if (pendingCount) pendingCount.textContent = mockLots.pending.length;
    if (missingCount) missingCount.textContent = mockLots.missing.length;
    if (liveCount) liveCount.textContent = mockLots.live.length;
    if (inactiveCount) inactiveCount.textContent = mockLots.inactive.length;
}

function updateSalePrice(lotId) {
    const lot = mockLots.pending.find(l => l.id === lotId);
    if (!lot) return;

    const costInput = document.querySelector(`tr[data-lot-id="${lotId}"] .cost-cell input`);
    const markupInput = document.querySelector(`tr[data-lot-id="${lotId}"] .markup-cell input`);
    const salePriceInput = document.querySelector(`tr[data-lot-id="${lotId}"] .sale-price-cell input`);

    if (!costInput || !markupInput || !salePriceInput) return;

    const cost = parseFloat(costInput.value) || 0;
    const markup = parseFloat(markupInput.value) || 0;
    const salePrice = cost * (1 + markup / 100);

    salePriceInput.value = salePrice.toFixed(2);
    lot.salePrice = salePrice;
}

function updateMarkup(lotId) {
    const lot = mockLots.pending.find(l => l.id === lotId);
    if (!lot) return;

    const costInput = document.querySelector(`tr[data-lot-id="${lotId}"] .cost-cell input`);
    const markupInput = document.querySelector(`tr[data-lot-id="${lotId}"] .markup-cell input`);
    const salePriceInput = document.querySelector(`tr[data-lot-id="${lotId}"] .sale-price-cell input`);

    if (!costInput || !markupInput || !salePriceInput) return;

    const cost = parseFloat(costInput.value) || 0;
    const salePrice = parseFloat(salePriceInput.value) || 0;
    const markup = cost > 0 ? ((salePrice - cost) / cost) * 100 : 0;

    markupInput.value = Math.round(markup);
    lot.markup = Math.round(markup);
}

function activateSelectedLots() {
    if (selectedLots.size === 0) return;

    const confirmed = confirm(`Are you sure you want to publish ${selectedLots.size} lots?`);
    if (!confirmed) return;

    // Move selected lots from pending to live
    selectedLots.forEach(lotId => {
        const lot = mockLots.pending.find(l => l.id === lotId);
        if (lot) {
            mockLots.live.push({
                ...lot,
                qtyAvailable: lot.qtyOnHand,
                qtyReserved: 0,
                status: 'active'
            });
            mockLots.pending = mockLots.pending.filter(l => l.id !== lotId);
        }
    });

    selectedLots.clear();
    loadTabCounts();
    loadTabContent(currentTab);
    showSuccess(`${selectedLots.size} lots published successfully!`);
}

function openLinkProductModal(lotId) {
    currentLotId = lotId;
    selectedProduct = null;
    allProducts = [...mockProducts];
    
    document.getElementById('link-product-modal').classList.add('show');
    setupProductSearchDropdown();
    updateSelectedProductPreview();
}

function closeLinkProductModal() {
    document.getElementById('link-product-modal').classList.remove('show');
    currentLotId = null;
    selectedProduct = null;
    document.getElementById('product-search').value = '';
    document.getElementById('product-filter').value = '';
    document.getElementById('selected-product-id').value = '';
    closeProductDropdown();
    document.getElementById('selected-product-preview').style.display = 'none';
    document.getElementById('send-to-review-btn').disabled = true;
}

function setupProductSearchDropdown() {
    const searchInput = document.getElementById('product-search');
    const filterInput = document.getElementById('product-filter');
    const dropdown = document.getElementById('product-dropdown');
    
    // Search input events
    searchInput.addEventListener('click', (e) => {
        e.stopPropagation();
        openProductDropdown();
    });
    
    searchInput.addEventListener('keydown', (e) => {
        if (e.key !== 'Escape' && e.key !== 'Tab') {
            e.preventDefault();
            openProductDropdown();
        }
    });
    
    // Filter input events
    filterInput.addEventListener('input', (e) => {
        const searchTerm = e.target.value;
        filterProducts(searchTerm);
    });
    
    // Close dropdown when clicking outside
    document.addEventListener('click', (e) => {
        if (!e.target.closest('.searchable-dropdown')) {
            closeProductDropdown();
        }
    });
}

function toggleProductDropdown() {
    const dropdown = document.getElementById('product-dropdown');
    const input = document.querySelector('.dropdown-input');
    
    if (dropdown.classList.contains('show')) {
        closeProductDropdown();
    } else {
        openProductDropdown();
    }
}

function openProductDropdown() {
    const dropdown = document.getElementById('product-dropdown');
    const input = document.querySelector('.dropdown-input');
    const inputRect = input.getBoundingClientRect();
    
    // Position the dropdown below the input using fixed positioning
    dropdown.style.position = 'fixed';
    dropdown.style.top = (inputRect.bottom + 5) + 'px';
    dropdown.style.left = inputRect.left + 'px';
    dropdown.style.width = inputRect.width + 'px';
    dropdown.style.zIndex = '9999';
    
    dropdown.classList.add('show');
    input.classList.add('open');
    
    // Load and display products
    renderProductOptions(allProducts);
    
    // Focus the filter input
    setTimeout(() => {
        document.getElementById('product-filter').focus();
    }, 100);
}

function closeProductDropdown() {
    const dropdown = document.getElementById('product-dropdown');
    const input = document.querySelector('.dropdown-input');
    
    dropdown.classList.remove('show');
    input.classList.remove('open');
}

function filterProducts(searchTerm) {
    if (!allProducts) return;
    
    const filtered = allProducts.filter(product => 
        product.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        product.sku.toLowerCase().includes(searchTerm.toLowerCase()) ||
        product.category.toLowerCase().includes(searchTerm.toLowerCase())
    );
    
    renderProductOptions(filtered);
}

function renderProductOptions(products) {
    const optionsContainer = document.getElementById('product-options');
    optionsContainer.innerHTML = products.map(product => `
        <div class="dropdown-option" onclick="selectProduct(${product.id})" data-id="${product.id}">
            <div style="font-weight: 600;">${product.name}</div>
            <div style="font-size: 12px; color: #6b7280; margin-top: 2px;">
                SKU: ${product.sku} • ${product.category}
            </div>
        </div>
    `).join('');
}

function selectProduct(productId) {
    selectedProduct = allProducts.find(p => p.id === productId);
    if (selectedProduct) {
        document.getElementById('product-search').value = selectedProduct.name;
        document.getElementById('selected-product-id').value = productId;
        closeProductDropdown();
        updateSelectedProductPreview();
    }
}

function updateSelectedProductPreview() {
    const preview = document.getElementById('selected-product-preview');
    const sendBtn = document.getElementById('send-to-review-btn');
    
    if (selectedProduct) {
        document.getElementById('selected-product-name').textContent = selectedProduct.name;
        document.getElementById('selected-product-sku').textContent = `SKU: ${selectedProduct.sku}`;
        document.getElementById('selected-product-category').textContent = selectedProduct.category;
        document.getElementById('selected-product-description').textContent = selectedProduct.description || 'No description available';
        document.getElementById('selected-product-image').src = selectedProduct.image_url || 'https://placehold.co/48x48/f3f4f6/6b7280?text=IMG';
        document.getElementById('selected-product-image').alt = selectedProduct.name;
        preview.style.display = 'block';
        sendBtn.disabled = false;
    } else {
        preview.style.display = 'none';
        sendBtn.disabled = true;
    }
}

function sendToReview() {
    if (!currentLotId || !selectedProduct) return;
    
    // Move lot from missing to pending
    const lotIndex = mockLots.missing.findIndex(lot => lot.id === currentLotId);
    if (lotIndex !== -1) {
        const lot = mockLots.missing[lotIndex];
        lot.status = 'pending';
        lot.productId = selectedProduct.id;
        lot.productName = selectedProduct.name;
        mockLots.pending.push(lot);
        mockLots.missing.splice(lotIndex, 1);
        
        loadTabContent();
        loadTabCounts();
    }
    
    closeLinkProductModal();
}

function openCreateProductModal(lotId) {
    const lot = mockLots.missing.find(l => l.id === lotId);
    const modal = document.getElementById('create-product-modal');
    
    if (modal) {
        if (lot) {
            const nameInput = document.getElementById('product-name');
            const skuInput = document.getElementById('product-sku');
            if (nameInput) nameInput.value = lot.itemDescription;
            if (skuInput) skuInput.value = lot.itemNo;
        }
        modal.classList.add('show');
    }
}

function closeCreateProductModal() {
    const modal = document.getElementById('create-product-modal');
    if (modal) {
        modal.classList.remove('show');
    }
}

function ignoreLot(lotId) {
    if (confirm('Are you sure you want to ignore this lot?')) {
        mockLots.missing = mockLots.missing.filter(l => l.id !== lotId);
        loadTabCounts();
        loadTabContent('missing');
        showSuccess('Lot ignored successfully!');
    }
}

function toggleLotStatus(lotId) {
    const lot = mockLots.live.find(l => l.id === lotId);
    let lotNumber = '';
    let isPublishing = false;
    
    if (lot) {
        lotNumber = lot.lotNo;
        lot.status = lot.status === 'active' ? 'inactive' : 'active';
        isPublishing = lot.status === 'active';
        if (lot.status === 'inactive') {
            // Move to inactive
            mockLots.inactive.push(lot);
            mockLots.live = mockLots.live.filter(l => l.id !== lotId);
        }
    } else {
        const inactiveLot = mockLots.inactive.find(l => l.id === lotId);
        if (inactiveLot) {
            lotNumber = inactiveLot.lotNo;
            inactiveLot.status = 'active';
            isPublishing = true;
            mockLots.live.push(inactiveLot);
            mockLots.inactive = mockLots.inactive.filter(l => l.id !== lotId);
        }
    }
    
    loadTabCounts();
    loadTabContent(currentTab);
    
    if (isPublishing) {
        showSuccess(`Publishing lot ${lotNumber}`);
        flashTabCount('live', 'green');
    } else {
        showUnpublish(`Unpublishing lot ${lotNumber}`);
        flashTabCount('inactive', 'red');
    }
}

function handleSearch() {
    const searchInput = document.getElementById('search-input');
    if (searchInput) {
        const searchTerm = searchInput.value.toLowerCase();
        console.log('Searching for:', searchTerm);
    }
}

function clearSearch() {
    const searchInput = document.getElementById('search-input');
    const searchClear = document.getElementById('search-clear');
    
    if (searchInput) searchInput.value = '';
    if (searchClear) searchClear.style.display = 'none';
    
    loadTabContent(currentTab);
}

function handleFilter() {
    console.log('Filtering lots...');
}

function exportLots() {
    showSuccess('Export functionality will be implemented');
}

function importLots() {
    showSuccess('Import functionality will be implemented');
}

function loadProductsForLinking() {
    // Mock product data for linking
    const products = [
        { id: 1, name: 'Surgical Gloves - Latex Free', sku: 'SG-LF-001' },
        { id: 2, name: 'Disposable Syringes 10ml', sku: 'DS-10-001' },
        { id: 3, name: 'Bandages - Elastic 5cm', sku: 'BE-5-001' }
    ];

    const productList = document.getElementById('product-list');
    if (!productList) return;

    productList.innerHTML = '';

    products.forEach(product => {
        const productItem = document.createElement('div');
        productItem.className = 'product-item';
        productItem.innerHTML = `
            <div class="product-info">
                <div class="product-name">${product.name}</div>
                <div class="product-sku">SKU: ${product.sku}</div>
            </div>
            <button class="btn btn-sm btn-primary" onclick="linkToProduct(${product.id})">Link</button>
        `;
        productList.appendChild(productItem);
    });
}

function linkToProduct(productId) {
    showSuccess('Product linked successfully!');
    closeLinkProductModal();
}

function saveNewProduct() {
    const nameInput = document.getElementById('product-name');
    const skuInput = document.getElementById('product-sku');
    const categoryInput = document.getElementById('product-category');

    if (!nameInput || !skuInput || !categoryInput) return;

    const name = nameInput.value;
    const sku = skuInput.value;
    const categoryId = categoryInput.value;

    if (!name || !sku || !categoryId) {
        showError('Please fill in all required fields');
        return;
    }

    showSuccess('Product created successfully!');
    closeCreateProductModal();
}

function editLot(lotId) {
    // Find the lot in any of the arrays
    let lot = mockLots.pending.find(l => l.id === lotId) ||
              mockLots.live.find(l => l.id === lotId) ||
              mockLots.inactive.find(l => l.id === lotId);
    
    if (!lot) {
        showError('Lot not found');
        return;
    }
    
    openAddLotModal(lot);
}

function openAddLotModal(lot = null) {
    const modal = document.getElementById('add-lot-modal');
    const title = document.getElementById('lot-modal-title');
    const saveBtn = document.getElementById('save-lot-btn');
    const form = document.getElementById('add-lot-form');
    
    if (!modal) return;
    
    if (lot) {
        // Edit mode
        title.textContent = 'Edit Lot';
        saveBtn.textContent = 'Save';
        
        // Populate form with lot data
        document.getElementById('lot-number').value = lot.lotNo || '';
        
        // Handle product selection
        if (lot.productId || lot.itemNo) {
            // Find the product by ID or item number
            const product = mockProducts.find(p => p.id === lot.productId || p.sku === lot.itemNo);
            if (product) {
                lotSelectedProduct = product;
                document.getElementById('lot-product-search').value = product.name;
                document.getElementById('lot-selected-product-id').value = product.id;
            }
        }
        
        document.getElementById('lot-item-desc').value = lot.itemDesc || '';
        document.getElementById('lot-expiration').value = lot.expirationDate || '';
        document.getElementById('lot-stock-group').value = lot.expStockGroup || '';
        document.getElementById('lot-value').value = lot.expValueOnHand || '';
        document.getElementById('lot-quantity').value = lot.expQuantityOnHand || lot.qtyOnHand || lot.qtyAvailable || '';
        document.getElementById('lot-manager').value = lot.productManager || '';
        document.getElementById('lot-vendor').value = lot.itemVendor || '';
        document.getElementById('lot-cost').value = lot.costPerUnit || '';
        document.getElementById('lot-markup').value = lot.markup || '';
        document.getElementById('lot-sale-price').value = lot.salePrice || '';
        document.getElementById('lot-status').value = lot.status || 'pending';
        
        // Store the lot ID for updating
        form.dataset.lotId = lot.id;
    } else {
        // Add mode
        title.textContent = 'Add New Lot';
        saveBtn.textContent = 'Save';
        form.reset();
        delete form.dataset.lotId;
    }
    
    // Load products for the dropdown
    loadProductsForLotModal();
    
    // Set up lot product dropdown
    setupLotProductDropdown();
    
    // Set up price calculation
    setupPriceCalculation();
    
    // Prevent modal from closing on Escape key
    const escapeHandler = (e) => {
        if (e.key === 'Escape' && modal.classList.contains('show')) {
            e.preventDefault();
            e.stopPropagation();
        }
    };
    document.addEventListener('keydown', escapeHandler);
    
    // Store the handler reference on the modal object
    modal._escapeHandler = escapeHandler;
    
    modal.classList.add('show');
}

function closeAddLotModal() {
    console.log('closeAddLotModal called'); // Debug log
    const modal = document.getElementById('add-lot-modal');
    if (modal) {
        // Remove the escape handler
        const escapeHandler = modal._escapeHandler;
        if (escapeHandler) {
            document.removeEventListener('keydown', escapeHandler);
            delete modal._escapeHandler;
        }
        
        modal.classList.remove('show');
        console.log('Modal closed'); // Debug log
    } else {
        console.log('Modal not found'); // Debug log
    }
}

function loadProductsForLotModal() {
    // Mock product data
    const products = [
        { id: 1, name: 'Surgical Gloves - Latex Free', sku: 'SG-LF-001' },
        { id: 2, name: 'Disposable Syringes 10ml', sku: 'DS-10-001' },
        { id: 3, name: 'Bandages - Elastic 5cm', sku: 'BE-5-001' },
        { id: 4, name: 'Surgical Masks - N95', sku: 'SM-N95-001' },
        { id: 5, name: 'Disposable Gowns - Medium', sku: 'DG-M-001' }
    ];

    const productSelect = document.getElementById('lot-product');
    if (!productSelect) return;

    // Clear existing options except the first one
    productSelect.innerHTML = '<option value="">Select Product</option>';

    products.forEach(product => {
        const option = document.createElement('option');
        option.value = product.id;
        option.textContent = `${product.name} (${product.sku})`;
        productSelect.appendChild(option);
    });
}

function setupPriceCalculation() {
    const costInput = document.getElementById('lot-cost');
    const markupInput = document.getElementById('lot-markup');
    const salePriceInput = document.getElementById('lot-sale-price');

    if (!costInput || !markupInput || !salePriceInput) return;

    function calculateSalePrice() {
        const cost = parseFloat(costInput.value) || 0;
        const markup = parseFloat(markupInput.value) || 0;
        const salePrice = cost * (1 + markup / 100);
        salePriceInput.value = salePrice.toFixed(2);
    }

    function calculateMarkup() {
        const cost = parseFloat(costInput.value) || 0;
        const salePrice = parseFloat(salePriceInput.value) || 0;
        const markup = cost > 0 ? ((salePrice - cost) / cost) * 100 : 0;
        markupInput.value = Math.round(markup);
    }

    costInput.addEventListener('input', calculateSalePrice);
    markupInput.addEventListener('input', calculateSalePrice);
    salePriceInput.addEventListener('input', calculateMarkup);
}

function saveLot() {
    const form = document.getElementById('add-lot-form');
    if (!form) return;

    const formData = new FormData(form);
    const lotId = form.dataset.lotId;
    
    // Validate required fields
    const lotNumber = formData.get('lot_number');
    const productId = document.getElementById('lot-selected-product-id').value;
    const quantity = formData.get('quantity');
    const expiration = formData.get('expiration');
    
    if (!lotNumber || !productId || !quantity || !expiration) {
        showError('Please fill in all required fields including selecting a product');
        return;
    }

    const lotData = {
        lotNo: lotNumber,
        productId: parseInt(productId),
        qtyOnHand: parseInt(quantity),
        expiration: expiration,
        costPerUnit: parseFloat(formData.get('cost_per_unit')) || 0,
        markup: parseFloat(formData.get('markup')) || 0,
        salePrice: parseFloat(formData.get('sale_price')) || 0,
        status: formData.get('status') || 'pending'
    };

    if (lotId) {
        // Update existing lot
        updateLot(parseInt(lotId), lotData);
    } else {
        // Add new lot
        addNewLot(lotData);
    }
    
    closeAddLotModal();
}

function addNewLot(lotData) {
    // Generate new ID
    const newId = Math.max(...Object.values(mockLots).flat().map(l => l.id)) + 1;
    
    // Get product info (in real app, this would come from the database)
    const products = {
        1: { name: 'Surgical Gloves - Latex Free', artNo: 'SG-LF-001' },
        2: { name: 'Disposable Syringes 10ml', artNo: 'DS-10-001' },
        3: { name: 'Bandages - Elastic 5cm', artNo: 'BE-5-001' },
        4: { name: 'Surgical Masks - N95', artNo: 'SM-N95-001' },
        5: { name: 'Disposable Gowns - Medium', artNo: 'DG-M-001' }
    };
    
    const product = products[lotData.productId];
    if (!product) {
        showError('Product not found');
        return;
    }
    
    const newLot = {
        id: newId,
        lotNo: lotData.lotNo,
        productName: product.name,
        artNo: product.artNo,
        qtyOnHand: lotData.qtyOnHand,
        expiration: lotData.expiration,
        costPerUnit: lotData.costPerUnit,
        markup: lotData.markup,
        salePrice: lotData.salePrice,
        realizedRevenue: 0,
        potentialRevenue: lotData.qtyOnHand * lotData.salePrice,
        status: lotData.status
    };
    
    // Add to appropriate array based on status
    if (lotData.status === 'active') {
        newLot.qtyAvailable = lotData.qtyOnHand;
        newLot.qtyReserved = 0;
        mockLots.live.push(newLot);
    } else if (lotData.status === 'inactive') {
        newLot.qtyAvailable = lotData.qtyOnHand;
        newLot.qtyReserved = 0;
        mockLots.inactive.push(newLot);
    } else {
        mockLots.pending.push(newLot);
    }
    
    loadTabCounts();
    loadTabContent(currentTab);
    showSuccess('Lot added successfully!');
}

function updateLot(lotId, lotData) {
    // Find and update the lot in the appropriate array
    let lot = mockLots.pending.find(l => l.id === lotId) ||
              mockLots.live.find(l => l.id === lotId) ||
              mockLots.inactive.find(l => l.id === lotId);
    
    if (!lot) {
        showError('Lot not found');
        return;
    }
    
    // Update lot properties
    lot.lotNo = lotData.lotNo;
    lot.qtyOnHand = lotData.qtyOnHand;
    lot.expiration = lotData.expiration;
    lot.costPerUnit = lotData.costPerUnit;
    lot.markup = lotData.markup;
    lot.salePrice = lotData.salePrice;
    
    // Update qtyAvailable for live/inactive lots
    if (lot.qtyAvailable !== undefined) {
        lot.qtyAvailable = lotData.qtyOnHand;
    }
    
    // Handle status change
    if (lotData.status !== lot.status) {
        // Remove from current array
        if (lot.status === 'pending') {
            mockLots.pending = mockLots.pending.filter(l => l.id !== lotId);
        } else if (lot.status === 'active') {
            mockLots.live = mockLots.live.filter(l => l.id !== lotId);
        } else if (lot.status === 'inactive') {
            mockLots.inactive = mockLots.inactive.filter(l => l.id !== lotId);
        }
        
        // Add to new array
        lot.status = lotData.status;
        if (lotData.status === 'active') {
            lot.qtyAvailable = lotData.qtyOnHand;
            lot.qtyReserved = 0;
            mockLots.live.push(lot);
        } else if (lotData.status === 'inactive') {
            lot.qtyAvailable = lotData.qtyOnHand;
            lot.qtyReserved = 0;
            mockLots.inactive.push(lot);
        } else {
            mockLots.pending.push(lot);
        }
    }
    
    loadTabCounts();
    loadTabContent(currentTab);
    showSuccess('Lot updated successfully!');
}

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-GB', {
        day: 'numeric',
        month: 'short',
        year: 'numeric'
    });
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('sv-SE', {
        style: 'currency',
        currency: 'SEK',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(amount);
}

function showSuccess(message) {
    showToast(message, 'success');
}

function showUnpublish(message) {
    showToast(message, 'unpublish');
}

function showError(message) {
    showToast('Error: ' + message, 'error');
}

function showToast(message, type = 'success') {
    // Remove any existing toast
    const existingToast = document.querySelector('.toast');
    if (existingToast) {
        existingToast.remove();
    }
    
    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast ${type === 'error' ? 'error' : ''} ${type === 'unpublish' ? 'unpublish' : ''}`;
    toast.textContent = message;
    
    // Add to page
    document.body.appendChild(toast);
    
    // Show toast
    setTimeout(() => {
        toast.classList.add('show');
    }, 100);
    
    // Hide and remove toast after 3 seconds
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => {
            if (toast.parentNode) {
                toast.parentNode.removeChild(toast);
            }
        }, 300);
    }, 3000);
}

function flashTabCount(tab, color) {
    const tabCount = document.getElementById(`${tab}-count`);
    if (tabCount) {
        // Remove any existing flash classes
        tabCount.classList.remove('flash-green', 'flash-red');
        
        // Add the appropriate flash class
        tabCount.classList.add(`flash-${color}`);
        
        // Remove the flash class after animation completes
        setTimeout(() => {
            tabCount.classList.remove(`flash-${color}`);
        }, 600);
    }
}

// Lot Product Dropdown Functions
let lotSelectedProduct = null;
let lotAllProducts = [];

function setupLotProductDropdown() {
    const searchInput = document.getElementById('lot-product-search');
    const filterInput = document.getElementById('lot-product-filter');
    const dropdown = document.getElementById('lot-product-dropdown');
    
    // Search input events
    searchInput.addEventListener('click', (e) => {
        e.stopPropagation();
        openLotProductDropdown();
    });
    
    searchInput.addEventListener('keydown', (e) => {
        if (e.key !== 'Escape' && e.key !== 'Tab') {
            e.preventDefault();
            openLotProductDropdown();
        }
    });
    
    // Filter input events
    filterInput.addEventListener('input', (e) => {
        const searchTerm = e.target.value;
        filterLotProducts(searchTerm);
    });
    
    // Close dropdown when clicking outside
    document.addEventListener('click', (e) => {
        if (!e.target.closest('.searchable-dropdown')) {
            closeLotProductDropdown();
        }
    });
}

function toggleLotProductDropdown() {
    const dropdown = document.getElementById('lot-product-dropdown');
    const input = document.querySelector('.searchable-dropdown .dropdown-input');
    
    if (dropdown.classList.contains('show')) {
        closeLotProductDropdown();
    } else {
        openLotProductDropdown();
    }
}

function openLotProductDropdown() {
    const dropdown = document.getElementById('lot-product-dropdown');
    const input = document.getElementById('lot-product-search');
    
    // CSS handles positioning, just show the dropdown
    dropdown.classList.add('show');
    input.classList.add('open');
    
    // Load and display products
    loadLotProducts();
    
    // Focus the filter input
    setTimeout(() => {
        document.getElementById('lot-product-filter').focus();
    }, 100);
}

function closeLotProductDropdown() {
    const dropdown = document.getElementById('lot-product-dropdown');
    const input = document.querySelector('.searchable-dropdown .dropdown-input');
    
    dropdown.classList.remove('show');
    input.classList.remove('open');
}

function loadLotProducts() {
    // Use the same mock products as the link product modal
    lotAllProducts = [...mockProducts];
    renderLotProductOptions(lotAllProducts);
}

function filterLotProducts(searchTerm) {
    if (!lotAllProducts) return;
    
    const filtered = lotAllProducts.filter(product => 
        product.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        product.sku.toLowerCase().includes(searchTerm.toLowerCase()) ||
        product.category.toLowerCase().includes(searchTerm.toLowerCase())
    );
    
    renderLotProductOptions(filtered);
}

function renderLotProductOptions(products) {
    const optionsContainer = document.getElementById('lot-product-options');
    optionsContainer.innerHTML = products.map(product => `
        <div class="dropdown-option" onclick="selectLotProduct(${product.id})" data-id="${product.id}">
            <div style="font-weight: 600;">${product.name}</div>
            <div style="font-size: 12px; color: #6b7280; margin-top: 2px;">
                SKU: ${product.sku} • ${product.category}
            </div>
        </div>
    `).join('');
}

function selectLotProduct(productId) {
    lotSelectedProduct = lotAllProducts.find(p => p.id === productId);
    if (lotSelectedProduct) {
        document.getElementById('lot-product-search').value = lotSelectedProduct.name;
        document.getElementById('lot-selected-product-id').value = productId;
        closeLotProductDropdown();
    }
}

// Import Lots Modal Functions
function openImportLotsModal() {
    const modal = document.getElementById('import-lots-modal');
    if (!modal) return;
    
    modal.classList.add('show');
}

function closeImportLotsModal() {
    const modal = document.getElementById('import-lots-modal');
    if (modal) {
        modal.classList.remove('show');
    }
}

function importLots() {
    // Placeholder function - will be implemented later
    console.log('Import lots functionality will be implemented');
    closeImportLotsModal();
}
