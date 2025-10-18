import frappe

frappe.whitelist(allow_guest=True)
def analyze(data_source : dict, analyze_type : str):
    from next_bi.analysis.services.analysis_service import AnalysisService

    service = AnalysisService()

    result = service.run_analysis(data_source, analyze_type)

