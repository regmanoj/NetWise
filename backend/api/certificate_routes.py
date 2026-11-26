from flask import request, jsonify, Blueprint, current_app, g, send_file
from datetime import datetime
import uuid
import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from io import BytesIO
import tempfile
from auth import require_auth
from data import get_main_competency_info

certificate_bp = Blueprint('certificates', __name__)

# In-memory storage for certificates (in production, use a database)
try:
    from db import db as mongo_db
except Exception:
    mongo_db = None

# In-memory fallback
certificates_db = {}

def generate_certificate_number():
    """Generate a unique certificate number"""
    timestamp = datetime.now().strftime("%Y%m%d")
    unique_id = str(uuid.uuid4())[:8].upper()
    return f"CERT-{timestamp}-{unique_id}"

def create_certificate_pdf(certificate_data):
    """Create a PDF certificate"""
    buffer = BytesIO()
    
    # Create the PDF document
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    story = []
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Create custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1,  # Center alignment
        textColor=colors.darkblue
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=20,
        alignment=1,
        textColor=colors.grey
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=12,
        alignment=0  # Left alignment
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=10,
        textColor=colors.darkblue
    )
    
    # Add certificate header
    story.append(Paragraph("🏆", title_style))
    story.append(Paragraph("Certificate of Achievement", title_style))
    story.append(Paragraph("Digital Competency Assessment", subtitle_style))
    story.append(Spacer(1, 20))
    
    # Add certificate text
    story.append(Paragraph(
        f"This is to certify that the participant has successfully completed the assessment for:",
        body_style
    ))
    story.append(Spacer(1, 10))
    
    # Add competency name
    story.append(Paragraph(
        f"<b>{certificate_data['competencyName']}</b>",
        ParagraphStyle(
            'CompetencyName',
            parent=styles['Heading2'],
            fontSize=18,
            spaceAfter=20,
            alignment=1,
            textColor=colors.darkblue
        )
    ))
    
    # Add achievement details
    story.append(Paragraph("Achievement Details:", heading_style))
    
    # Create achievement details table
    achievement_data = [
        ["Overall Competence:", f"{certificate_data['percentage']}%"],
        ["Competence Level:", certificate_data['competenceLevel']],
        ["Score:", f"{certificate_data['overallCompetence']} out of {certificate_data['maxPossible']} points"],
        ["Completion Date:", certificate_data['completionDate']],
        ["Certificate Number:", certificate_data['certificateNumber']]
    ]
    
    achievement_table = Table(achievement_data, colWidths=[2*inch, 3*inch])
    achievement_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    story.append(achievement_table)
    story.append(Spacer(1, 20))
    
    # Add sub-competency performance
    story.append(Paragraph("Sub-Competency Performance:", heading_style))
    
    sub_comp_data = [["Sub-Competency", "Score"]]
    for key, data in certificate_data['subCompetencies'].items():
        sub_comp_data.append([data['title'], f"{data['average_competence']}/3"])
    
    sub_comp_table = Table(sub_comp_data, colWidths=[3.5*inch, 1.5*inch])
    sub_comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    story.append(sub_comp_table)
    story.append(Spacer(1, 30))
    
    # Add certificate footer
    story.append(Paragraph(
        "This certificate is valid and can be verified through our platform.",
        body_style
    ))
    story.append(Spacer(1, 20))
    
    # Add signature line
    story.append(Paragraph(
        "_________________________",
        ParagraphStyle(
            'SignatureLine',
            parent=styles['Normal'],
            fontSize=14,
            spaceAfter=5,
            alignment=1
        )
    ))
    story.append(Paragraph(
        "Digital Competency Assessment Platform",
        ParagraphStyle(
            'SignatureText',
            parent=styles['Normal'],
            fontSize=10,
            alignment=1,
            textColor=colors.grey
        )
    ))
    
    # Build the PDF
    doc.build(story)
    
    # Get the PDF content
    pdf_content = buffer.getvalue()
    buffer.close()
    
    return pdf_content

@certificate_bp.route("/generate", methods=["POST"])
@require_auth
def generate_certificate():
    """Generate a certificate for completed assessment"""
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    # Get user info from authenticated request
    user_data = g.user
    user_id = user_data.get('user_id') if user_data else None
    username = user_data.get('username') if user_data else None
    
    if not user_id:
        return jsonify({"error": "User authentication required"}), 401
    
    # Extract data from request
    competency_id = data.get('competencyId')
    competency_name = data.get('competencyName')
    results = data.get('results')
    
    if not all([competency_id, competency_name, results]):
        return jsonify({"error": "Missing required data"}), 400
    
    # Generate certificate data
    certificate_id = str(uuid.uuid4())
    certificate_number = generate_certificate_number()
    completion_date = datetime.now().isoformat()
    
    # Calculate competence level
    percentage = results.get('overall_competence', {}).get('percentage', 0)
    if percentage >= 90:
        competence_level = "Expert"
    elif percentage >= 75:
        competence_level = "Advanced"
    elif percentage >= 60:
        competence_level = "Intermediate"
    elif percentage >= 40:
        competence_level = "Beginner"
    else:
        competence_level = "Novice"
    
    # Create certificate data
    certificate_data = {
        'id': certificate_id,
        'userId': user_id,
        'username': username,
        'competencyId': competency_id,
        'competencyName': competency_name,
        'overallCompetence': results.get('overall_competence', {}).get('total', 0),
        'maxPossible': results.get('overall_competence', {}).get('max_possible', 0),
        'percentage': percentage,
        'competenceLevel': competence_level,
        'completionDate': completion_date,
        'certificateNumber': certificate_number,
        'subCompetencies': results.get('sub_competency_competences', {})
    }
    
    # Store certificate in MongoDB if available, otherwise use in-memory dict
    if mongo_db is not None:
        mongo_db.certificates.replace_one({'id': certificate_id}, certificate_data, upsert=True)
    else:
        certificates_db[certificate_id] = certificate_data
    
    return jsonify({
        "message": "Certificate generated successfully",
        "certificateId": certificate_id,
        "certificateNumber": certificate_number
    }), 201

@certificate_bp.route("", methods=["GET"])
@require_auth
def get_user_certificates():
    """Get all certificates for the authenticated user"""
    user_data = g.user
    user_id = user_data.get('user_id') if user_data else None
    
    if not user_id:
        return jsonify({"error": "User authentication required"}), 401
    
    # Filter certificates by user ID
    user_certificates = []
    for cert_id, cert_data in certificates_db.items():
        if cert_data.get('userId') == user_id:
            user_certificates.append({
                'id': cert_id,
                'competencyName': cert_data['competencyName'],
                'competencyId': cert_data['competencyId'],
                'percentage': cert_data['percentage'],
                'completionDate': cert_data['completionDate'],
                'certificateNumber': cert_data['certificateNumber']
            })
    
    # Sort by completion date (newest first)
    user_certificates.sort(key=lambda x: x['completionDate'], reverse=True)
    
    return jsonify({
        "certificates": user_certificates
    }), 200

@certificate_bp.route("/<certificate_id>", methods=["GET"])
@require_auth
def get_certificate(certificate_id):
    """Get a specific certificate by ID"""
    user_data = g.user
    user_id = user_data.get('user_id') if user_data else None
    
    if not user_id:
        return jsonify({"error": "User authentication required"}), 401
    
    # Get certificate from database
    certificate_data = certificates_db.get(certificate_id)
    
    if not certificate_data:
        return jsonify({"error": "Certificate not found"}), 404
    
    # Check if user owns this certificate
    if certificate_data.get('userId') != user_id:
        return jsonify({"error": "Access denied"}), 403
    
    return jsonify({
        "certificate": certificate_data
    }), 200

@certificate_bp.route("/<certificate_id>/download", methods=["GET"])
@require_auth
def download_certificate(certificate_id):
    """Download certificate as PDF"""
    user_data = g.user
    user_id = user_data.get('user_id') if user_data else None
    
    if not user_id:
        return jsonify({"error": "User authentication required"}), 401
    
    # Get certificate from database
    certificate_data = certificates_db.get(certificate_id)
    
    if not certificate_data:
        return jsonify({"error": "Certificate not found"}), 404
    
    # Check if user owns this certificate
    if certificate_data.get('userId') != user_id:
        return jsonify({"error": "Access denied"}), 403
    
    try:
        # Generate PDF
        pdf_content = create_certificate_pdf(certificate_data)
        
        # Create response with PDF
        from flask import Response
        response = Response(pdf_content, mimetype='application/pdf')
        response.headers['Content-Disposition'] = f'attachment; filename=certificate-{certificate_data["certificateNumber"]}.pdf'
        
        return response
        
    except Exception as e:
        current_app.logger.error(f"Error generating PDF: {str(e)}")
        return jsonify({"error": "Failed to generate PDF"}), 500 