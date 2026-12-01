/*
 * Corvallen University (fictional) — site behaviour.
 * Mobile navigation, course finder filtering, contact form validation,
 * back-to-top button and footer year. No external libraries, no data sent anywhere.
 */
(function () {
    "use strict";

    // Mobile navigation toggle: opens/closes the menu and keeps aria-expanded in sync.
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.getElementById("main-nav");

    if (toggle && nav) {
        toggle.addEventListener("click", function () {
            var isOpen = nav.classList.toggle("open");
            toggle.setAttribute("aria-expanded", String(isOpen));
        });

        // Close the menu with Escape for keyboard users.
        document.addEventListener("keydown", function (event) {
            if (event.key === "Escape" && nav.classList.contains("open")) {
                nav.classList.remove("open");
                toggle.setAttribute("aria-expanded", "false");
                toggle.focus();
            }
        });
    }

    // Course finder: filters table rows by free text, school and level.
    var courseTable = document.getElementById("course-table");

    if (courseTable) {
        var searchInput = document.getElementById("course-search");
        var schoolSelect = document.getElementById("course-school");
        var levelSelect = document.getElementById("course-level");
        var countLabel = document.getElementById("course-count");
        var rows = Array.prototype.slice.call(courseTable.querySelectorAll("tbody tr"));

        var applyFilters = function () {
            var term = searchInput.value.trim().toLowerCase();
            var school = schoolSelect.value;
            var level = levelSelect.value;
            var visible = 0;

            rows.forEach(function (row) {
                var matchesTerm = term === "" || row.textContent.toLowerCase().indexOf(term) !== -1;
                var matchesSchool = school === "" || row.dataset.school === school;
                var matchesLevel = level === "" || row.dataset.level === level;
                var show = matchesTerm && matchesSchool && matchesLevel;

                row.hidden = !show;
                if (show) {
                    visible += 1;
                }
            });

            countLabel.textContent = visible + " of " + rows.length + " courses shown";
        };

        searchInput.addEventListener("input", applyFilters);
        schoolSelect.addEventListener("change", applyFilters);
        levelSelect.addEventListener("change", applyFilters);
        applyFilters();
    }

    // Contact form: client-side validation only. Nothing is submitted to a server.
    var form = document.getElementById("contact-form");

    if (form) {
        var status = document.getElementById("form-status");
        var EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        var setError = function (field, message) {
            var holder = document.getElementById(field.id + "-error");
            if (holder) {
                holder.textContent = message;
            }
            field.setAttribute("aria-invalid", message ? "true" : "false");
        };

        form.addEventListener("submit", function (event) {
            event.preventDefault();
            var isValid = true;
            var name = form.elements.fullname;
            var email = form.elements.email;
            var topic = form.elements.topic;
            var message = form.elements.message;

            setError(name, name.value.trim() ? "" : "Please enter your name.");
            setError(email, EMAIL_PATTERN.test(email.value.trim()) ? "" : "Please enter a valid email address.");
            setError(topic, topic.value ? "" : "Please choose a topic.");
            setError(message, message.value.trim().length >= 10 ? "" : "Please write at least 10 characters.");

            [name, email, topic, message].forEach(function (field) {
                if (field.getAttribute("aria-invalid") === "true") {
                    isValid = false;
                }
            });

            if (!isValid) {
                status.className = "form-status";
                form.querySelector("[aria-invalid='true']").focus();
                return;
            }

            status.textContent = "Thank you, " + name.value.trim() +
                ". This is a demonstration site, so your message was not sent anywhere.";
            status.className = "form-status success";
            form.reset();
        });
    }

    // Back-to-top button appears after scrolling down.
    var topButton = document.querySelector(".back-to-top");

    if (topButton) {
        window.addEventListener("scroll", function () {
            topButton.classList.toggle("visible", window.scrollY > 500);
        }, { passive: true });
        topButton.addEventListener("click", function () {
            window.scrollTo({ top: 0 });
        });
    }

    // Footer year.
    var yearHolder = document.getElementById("year");
    if (yearHolder) {
        yearHolder.textContent = String(new Date().getFullYear());
    }
})();
