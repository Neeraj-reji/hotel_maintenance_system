// frappe.pages['director-maintenance'].on_page_load = function(wrapper) {
// 	var page = frappe.ui.make_app_page({
// 		parent: wrapper,
// 		title: 'custom dashboard',
// 		single_column: true
// 	});
// }

frappe.pages['director-maintenance'].on_page_load = function(wrapper) {
    var page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Director Maintenance Dashboard',
        single_column: true
    });

    // Render Dashboard Elements Container
    $(wrapper).find('.layout-main-section').html(`
        <div class="row" id="director-kpis" style="margin-bottom: 30px;"></div>
        <h3>Property Health Matrix</h3>
        <div class="table-responsive" style="background: #fff; padding: 15px; border-radius: 4px; border: 1px solid #d1d8dd;">
            <table class="table table-bordered table-hover">
                <thead>
                    <tr>
                        <th>Property</th><th>GM</th><th>Open Issues</th><th>Completed (30 Days)</th><th>Negative Points (30 Days)</th><th>Health Score</th>
                    </tr>
                </thead>
                <tbody id="health-table-body"></tbody>
            </table>
        </div>
    `);

    // Fetch and Populate Matrix Data
    frappe.call({
        method: 'hotel_maintenance.hotel_maintenance.dashboard_api.get_director_dashboard_data',
        callback: function(r) {
            if(r.message) {
                let kpis = r.message.kpis;
                // Append KPI elements [cite: 22]
                $('#director-kpis').html(`
                    ${renderCard('Open Issues Today', kpis.open_issues_today, 'red')}
                    ${renderCard('Overdue Work Orders', kpis.overdue_wos, 'orange')}
                    ${renderCard('Negative Reviews (7d)', kpis.neg_reviews_7d, 'darkred')}
                    ${renderCard('Avg Resolution Time', kpis.avg_res_time, 'blue')}
                `);

                // Append Table Rows [cite: 23]
                let rows = '';
                r.message.health_table.forEach(p => {
                    let badge_color = p.health_score > 75 ? 'green' : p.health_score > 40 ? 'orange' : 'red';
                    rows += `<tr>
                        <td><b>${p.property}</b></td>
                        <td>${p.gm}</td>
                        <td><span class="label label-danger">${p.open_issues}</span></td>
                        <td><span class="label label-success">${p.completed_issues}</span></td>
                        <td><span class="label label-default">${p.negative_points}</span></td>
                        <td><span class="indicator ${badge_color}"><b>${p.health_score} / 100</b></span></td>
                    </tr>`;
                });
                $('#health-table-body').html(rows);
            }
        }
    });

    // 3.1 Real-time toast notification on new Negative Review [cite: 24]
    frappe.realtime.on('desktop_notification', function(data) {
        frappe.show_alert({
            message: __(data.message),
            indicator: 'red'
        }, 7); // Displays a persistent 7 second toast overlay view banner
    });
};

function renderCard(title, val, color) {
    return `<div class="col-sm-3">
        <div style="background:#fff; padding:20px; border-radius:4px; border:1px solid #d1d8dd; border-top: 4px solid ${color};">
            <div class="text-muted text-uppercase small font-weight-bold">${__(title)}</div>
            <div style="font-size: 28px; font-weight: bold; margin-top: 10px; color: #36414c;">${val}</div>
        </div>
    </div>`;
}