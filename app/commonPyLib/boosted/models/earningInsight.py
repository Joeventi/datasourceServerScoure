



from pydantic import BaseModel


class Remark(BaseModel):
    header: str
    detail: str
    sentiment: str = None

class EarningReport(BaseModel):
    releaseDate: str
    quarter: int
    year: int
    details: list[Remark] = []
    callSummary: str
    commonRemarks: list[Remark] = []
    droppedRemarks: list[Remark] = []
    qaSummary: str
    qaDetails: list[Remark] = []

    def toText(self) -> str:
        content = f"""Earnings Report for {self.quarter}Q{self.year}:
        Release Date: {self.releaseDate}
        Call Summary: 
        {self.callSummary}

        Details:

        """
        for detail in self.details:
            content += f"{detail.header}: {detail.detail}\n"
        return content


class EarningInsight(BaseModel):
    earningsReport: EarningReport
    reportComparison: list[Remark] = []

    @classmethod
    def initFromBoostedDict(cls, boostedData: dict) -> 'EarningInsight':
        obj = {}
        reportComparison = boostedData.get("report_comparison", [])
        earingReport = boostedData.get("earnings_report", {})
        releaseDate = earingReport.get("release_date", None)
        releaseDate = releaseDate.strftime('%Y-%m-%d') if releaseDate != None else ""
        obj["earningsReport"] = {
            "releaseDate": releaseDate,
            "quarter": earingReport.get("quarter"),
            "year": earingReport.get("year"),
            "details": earingReport.get("details", []),
            "callSummary": earingReport.get("call_summary", ""),
            "commonRemarks": earingReport.get("common_remarks", []),
            "droppedRemarks": earingReport.get("dropped_remarks", []),
            "qaSummary": earingReport.get("qa_summary", ""),
            "qaDetails": earingReport.get("qa_details", []),
        }
        if len(reportComparison) > 0:
            obj["reportComparison"] = [Remark(**x) for x in reportComparison]
        else:
            obj["reportComparison"] = []
        return cls(**obj)
    
    def toText(self) -> str:
        return self.earningsReport.toText()
