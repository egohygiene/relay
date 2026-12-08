/* Copyright 2026 Ego Hygiene */
/* SPDX-License-Identifier: MIT */

(() => {
    "use strict";
    const keys = new Set(["q", "state", "evidence", "entity"]);
    const safe = (value) => value.length > 0 && value.length <= 512
        && !/[\\\u0000-\u001f\u007f]/u.test(value) && !/%[a-f0-9]{2}/iu.test(value);
    const links = [...document.querySelectorAll("[data-organization-return]")];
    const refresh = () => {
        const current = new URL(location.href);
        for (const link of links) {
            try {
                const target = new URL(link.dataset.organizationDashboard);
                if (target.protocol !== "https:" || target.username || target.password || target.port
                    || target.search || target.hash) continue;
                target.searchParams.set("repository", link.dataset.sourceRepository);
                target.searchParams.set("view", link.dataset.organizationView);
                for (const name of keys) {
                    const values = current.searchParams.getAll(name);
                    if (values.length === 1 && safe(values[0])) target.searchParams.set(name, values[0]);
                }
                link.href = target.href;
            } catch { /* The static, explicitly selected return remains usable. */ }
        }
    };
    for (const link of links) for (const event of ["focus", "pointerdown", "click"]) link.addEventListener(event, refresh);
    for (const event of ["input", "change"]) document.addEventListener(event, () => queueMicrotask(refresh));
    addEventListener("popstate", refresh);
    refresh();
})();
