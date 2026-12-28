(function () {
  "use strict";

  var products = Array.isArray(window.UROVO_PRODUCT_DATA) ? window.UROVO_PRODUCT_DATA : [];
  var categories = Array.isArray(window.UROVO_PRODUCT_CATEGORIES) ? window.UROVO_PRODUCT_CATEGORIES : [];
  var state = { category: "all", query: "" };
  var grid = document.getElementById("pc-product-grid");
  var featuredGrid = document.getElementById("pc-featured-grid");
  var categoryGrid = document.getElementById("pc-category-grid");
  var filterTabs = document.getElementById("pc-filter-tabs");
  var search = document.getElementById("pc-product-search");
  var count = document.getElementById("pc-product-count");
  var empty = document.getElementById("pc-product-empty");
  var dialog = document.getElementById("pc-product-dialog");
  var dialogContent = document.getElementById("pc-dialog-content");
  var nav = document.getElementById("pc-main-nav");
  var menuButton = document.getElementById("pc-menu-toggle");

  if (!grid || !featuredGrid || !categoryGrid || !filterTabs) return;

  function escapeHtml(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#039;");
  }

  function normalize(value) {
    return String(value || "")
      .toLocaleLowerCase("vi-VN")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "");
  }

  function categoryLabel(id) {
    var category = categories.find(function (item) { return item.id === id; });
    return category ? category.label : "Sản phẩm UROVO";
  }

  function specsMarkup(specs) {
    return (specs || []).slice(0, 3).map(function (item) {
      return "<li>" + escapeHtml(item) + "</li>";
    }).join("");
  }

  function actionMarkup(product, extraClass) {
    var primary = product.detailUrl
      ? '<a class="pc-button" href="' + escapeHtml(product.detailUrl) + '">' + escapeHtml(product.detailLabel || "Mở trang chi tiết") + "</a>"
      : '<button class="pc-button" type="button" data-open-id="' + escapeHtml(product.id) + '">Xem thông tin</button>';
    return '<div class="pc-card-actions ' + (extraClass || "") + '">' + primary + (product.detailUrl ? '<button class="pc-button pc-button--ghost" type="button" data-open-id="' + escapeHtml(product.id) + '">Xem nhanh</button>' : "") + "</div>";
  }

  function renderFeatured() {
    var featured = products.filter(function (product) { return product.featured; });
    featuredGrid.innerHTML = featured.map(function (product) {
      return '<article class="pc-feature-card">'
        + '<div class="pc-feature-card__image"><img src="' + escapeHtml(product.image) + '" alt="' + escapeHtml(product.title) + '" loading="lazy" decoding="async"></div>'
        + '<div class="pc-feature-card__body">'
        + '<span class="pc-card-kicker">' + escapeHtml(product.subcategory) + '</span>'
        + '<h3>' + escapeHtml(product.model) + '</h3>'
        + '<p>' + escapeHtml(product.summary) + '</p>'
        + '<ul>' + specsMarkup(product.specs) + '</ul>'
        + actionMarkup(product)
        + '</div></article>';
    }).join("");
  }

  function renderCategoryCards() {
    categoryGrid.innerHTML = categories.map(function (category) {
      var total = products.filter(function (product) { return product.category === category.id; }).length;
      return '<button class="pc-category-card" type="button" data-category="' + escapeHtml(category.id) + '">'
        + '<img src="' + escapeHtml(category.icon) + '" alt="" loading="lazy" decoding="async">'
        + '<strong>' + escapeHtml(category.label) + '</strong>'
        + '<small>' + total + ' sản phẩm</small>'
        + '</button>';
    }).join("");
  }

  function renderFilterTabs() {
    var all = '<button class="pc-filter-tab" type="button" data-filter="all">Tất cả sản phẩm <span>(' + products.length + ')</span></button>';
    var rest = categories.map(function (category) {
      var total = products.filter(function (product) { return product.category === category.id; }).length;
      return '<button class="pc-filter-tab" type="button" data-filter="' + escapeHtml(category.id) + '">' + escapeHtml(category.label) + ' <span>(' + total + ')</span></button>';
    }).join("");
    filterTabs.innerHTML = all + rest;
    updateActiveFilters();
  }

  function filteredProducts() {
    var query = normalize(state.query);
    return products.filter(function (product) {
      var matchesCategory = state.category === "all" || product.category === state.category;
      var haystack = normalize([product.model, product.title, product.subcategory, product.summary].concat(product.specs || []).join(" "));
      return matchesCategory && (!query || haystack.indexOf(query) !== -1);
    });
  }

  function renderProducts() {
    var result = filteredProducts();
    grid.innerHTML = result.map(function (product, index) {
      return '<article class="pc-product-card">'
        + '<button class="pc-product-card__image" type="button" data-open-id="' + escapeHtml(product.id) + '" aria-label="Xem thông tin ' + escapeHtml(product.model) + '">'
        + (product.status ? '<span class="pc-badge">' + escapeHtml(product.status) + '</span>' : "")
        + '<img src="' + escapeHtml(product.image) + '" alt="' + escapeHtml(product.title) + '" loading="' + (index < 4 ? "eager" : "lazy") + '" decoding="async">'
        + '</button>'
        + '<div class="pc-product-card__body">'
        + '<span class="pc-card-kicker">' + escapeHtml(product.subcategory) + '</span>'
        + '<h3>' + escapeHtml(product.model) + '</h3>'
        + '<p class="pc-product-card__title">' + escapeHtml(product.title) + '</p>'
        + '<ul>' + specsMarkup(product.specs) + '</ul>'
        + actionMarkup(product)
        + '</div></article>';
    }).join("");
    empty.hidden = result.length !== 0;
    count.innerHTML = "Hiển thị <strong>" + result.length + "</strong> / " + products.length + " sản phẩm";
  }

  function updateActiveFilters() {
    document.querySelectorAll("[data-filter]").forEach(function (button) {
      button.classList.toggle("is-active", button.getAttribute("data-filter") === state.category);
    });
    document.querySelectorAll("[data-category]").forEach(function (button) {
      button.classList.toggle("is-active", button.getAttribute("data-category") === state.category);
    });
  }

  function setCategory(category) {
    state.category = category;
    updateActiveFilters();
    renderProducts();
    var catalog = document.getElementById("catalog");
    if (catalog && window.innerWidth < 801) catalog.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function openProduct(productId) {
    var product = products.find(function (item) { return item.id === productId; });
    if (!product || !dialog || !dialogContent) return;
    var technical = (product.technical || []).map(function (item) {
      var icon = item[2] ? '<span class="pc-dialog__spec-icon"><img src="' + escapeHtml(item[2]) + '" alt=""></span>' : "";
      return '<div class="pc-dialog__spec-item">' + icon + '<span><dt>' + escapeHtml(item[0]) + "</dt><dd>" + escapeHtml(item[1]) + "</dd></span></div>";
    }).join("");
    dialog.classList.toggle("pc-dialog--technical", Boolean(technical));
    var link = product.detailUrl
      ? '<a class="pc-button" href="' + escapeHtml(product.detailUrl) + '">' + escapeHtml(product.detailLabel || "Mở trang chi tiết") + "</a>"
      : '<span class="pc-dialog__status">Thông tin danh mục local. Trang chi tiết model này sẽ được bổ sung riêng khi có đủ tài nguyên nội bộ.</span>';
    dialogContent.innerHTML = '<div class="pc-dialog__layout">'
      + '<div class="pc-dialog__image"><img src="' + escapeHtml(product.image) + '" alt="' + escapeHtml(product.title) + '"></div>'
      + '<div class="pc-dialog__content">'
      + '<span class="pc-card-kicker">' + escapeHtml(product.subcategory) + '</span>'
      + '<h2>' + escapeHtml(product.model) + '</h2>'
      + '<p>' + escapeHtml(product.summary) + '</p>'
      + (technical ? '<dl class="pc-dialog__specs">' + technical + '</dl>' : '<ul class="pc-dialog__specs">' + specsMarkup(product.specs) + '</ul>')
      + '<div class="pc-card-actions">' + link + '</div>'
      + '</div></div>';
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "open");
  }

  document.addEventListener("click", function (event) {
    var productTrigger = event.target.closest("[data-open-id]");
    if (productTrigger) openProduct(productTrigger.getAttribute("data-open-id"));
    var filterTrigger = event.target.closest("[data-filter]");
    if (filterTrigger) setCategory(filterTrigger.getAttribute("data-filter"));
    var categoryTrigger = event.target.closest("[data-category]");
    if (categoryTrigger) setCategory(categoryTrigger.getAttribute("data-category"));
    if (event.target.closest("[data-close-dialog]") && dialog) dialog.close();
  });

  if (search) {
    search.addEventListener("input", function (event) {
      state.query = event.target.value;
      renderProducts();
    });
  }

  if (menuButton && nav) {
    menuButton.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      menuButton.setAttribute("aria-expanded", String(open));
    });
  }

  renderCategoryCards();
  renderFilterTabs();
  renderFeatured();
  renderProducts();
}());
