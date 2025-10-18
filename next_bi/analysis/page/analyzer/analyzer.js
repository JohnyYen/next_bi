import { createApp } from "vue";
import AnalyzerPage from "/assets/next_bi/js/components/AnalyzerPage.vue";


frappe.pages['analyzer'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Analyzer',
		single_column: true
	});
	$(wrapper).find('.layout-main-section').append('<div id="analyzer-app"></div>')
	
   	createApp(AnalyzerPage).mount('#analyzer-app');
}



