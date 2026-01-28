from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime

from core.storage.file_manager import append_submission
from core.ai.age_estimator import estimate_grade


@api_view(['POST'])
def submit_story(request):
    data = request.data

    analysis = estimate_grade(data["story"])

    submission = {
        "submission_id": f"sub_{datetime.now().timestamp()}",
        "image_id": data.get("image_id"),
        "story": data["story"],
        "estimated_grade": analysis["estimated_grade"],
        "confidence": analysis["confidence"],
        "signals": analysis["signals"],
        "timestamp": datetime.now().isoformat()
    }

    append_submission(data["student_id"], submission)

    return Response({
        "message": "Story analyzed",
        "analysis": analysis
    })
