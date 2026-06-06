// frappe.pages['gm-maintenance-dashb'].on_page_load = function(wrapper) {
// 	var page = frappe.ui.make_app_page({
// 		parent: wrapper,
// 		title: 'gm-maintenance-dashboard',
// 		single_column: true
// 	});
// }

frappe.pages['gm-maintenance-dashb'].on_page_load = function(wrapper) {
    var page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Property GM Maintenance Dashboard',
        single_column: true
    });

    $(wrapper).find('.layout-main-section').html(`
        <h4 id="property-header" style="margin-bottom: 20px; color:#525252;"></h4>
        <div class="row" id="gm-kpis"></div>
    `);

    frappe.call({
        method: 'hotel_maintenance.hotel_maintenance.dashboard_api.get_gm_dashboard_data',
        callback: function(r) {
            if(r.message) {
                if(r.message.error) {
                    $('#property-header').text(r.message.error);
                    return;
                }

                $('#property-header').text(`Assigned Managed Location: ${r.message.property}`);
                
                // Render exact functional targets requested [cite: 26, 27, 28]
                $('#gm-kpis').html(`
                    ${renderGMCard('Open Maintenance Issues', r.message.open_issues, 'orange')}
                    ${renderGMCard('Overdue Work Orders', r.message.overdue_wos, 'red')}
                    ${renderGMCard('Negative Points Cumulative', r.message.total_points, 'purple')}
                    ${renderGMCard('Escalation Warning Count', r.message.escalation_warnings, 'darkred')}
                `);
            }
        }
    });
};

function renderGMCard(title, val, border_color) {
    return `<div class="col-sm-3">
        <div style="background:#fff; padding:25px; border-radius:6px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); border-left: 5px solid ${border_color};">
            <div style="color: #8d99a6; font-weight: 500; font-size: 12px; text-transform: uppercase; letter-spacing: 0.5px;">${__(title)}</div>
            <div style="font-size: 32px; font-weight: 700; margin-top: 8px; color: #36414c;">${val}</div>
        </div>
    </div>`;
}