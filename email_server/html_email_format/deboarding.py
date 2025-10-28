
# Mail to Agent after rejection of deboarding request
def deboarding_rejected_mail_agent_html(agent_name, admin_name, reject_reason, admin_type, deboarding_customer_number):
    html_body = f"""
        <html>
            <body>
                <p>Dear {agent_name},</p>
                <p>We want to inform you that your deboarding request has been rejected by <span style="font-weight: bold;">{admin_type}: {admin_name}.</span>
                    <br><b>Reason for Rejection: {reject_reason}</b>
                <p>
                   <br>If you require further clarification or have any concerns,
                   <br>please feel free to reach out to your State Head or contact our support team at {deboarding_customer_number}.

                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA Global Pvt. Ltd.<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body



# Mail to Agent after approved of deboarding request
def deboarding_approved_mail_agent_html(agent_name, admin_name, admin_type, deboarding_customer_number):
    html_body = f"""
        <html>
            <body>
                <p>Dear {agent_name},</p>
                <p>We would like to inform you that your deboarding request has been approved by <span style="font-weight: bold;">{admin_type}: {admin_name}.</span>
                </p>
                <p>
                   <br>Your deboarding process will now be initiated, and any necessary formalities will be communicated to you shortly. 
                   <br>If you have any questions or require further assistance, please reach out to {deboarding_customer_number}.
                
                   Thank you for your time and contributions.
                </p>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA Global Pvt. Ltd.<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body


# Mail to DS for approval when agent request deboard
def deboarding_approved_mail_agent_ds_html(ds_name, agent_name, agent_code, agent_mobile, agent_state, agent_district, deboarding_customer_number):
    html_body = f"""
        <html>
            <body>
                <p>Dear {ds_name},</p>

                <p>I hope you are doing well.</p>

                <p>This is to inform you that the following agent has been deboarded from the system:<p>
                <p><b>Agent Details:</b></p>
                    <ul>
                        <li><b>Agent Name: {agent_name}</b></li>
                        <li><b>Agent Code: {agent_code}</b></li>
                        <li><b>Mobile Number: {agent_mobile}</b></li>
                        <li><b>District: {agent_district}</b></li>
                        <li><b>State: {agent_state}</b></li>
                    </ul>
                </p>
                <p>
                    Please update your records accordingly. Let us know if you require any further information.
                    For any further clarifications, please contact Veda - our super-agent assistant - {deboarding_customer_number}.
                </p>
                
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA Global Pvt. Ltd.<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body


# Mail to TM, SH, RM, and FT for approval when agent request deboard
def deboarding_approved_mail_agent_admin_html(agent_name, agent_code, ds_name, tm_name, sh_name, rm_name, ft_name):
    html_body = f"""
        <html>
            <body>
                <p>Dear Team,</p>
                <p>This is to inform you that 
                            <span style="font-weight: bold;">
                                Agent name: {agent_name}, Agent code: {agent_code}
                            </span> 
                            has been successfully deboarded from the system.
                <br>The agent was mapped under <span style="font-weight: bold;">Distributor: {ds_name}, Territory manager: {tm_name}, State head: {sh_name}, Regional manager: {rm_name}</span>.
                </p>
                <p>
                    Kindly take note of this change and update your records accordingly. If any action is required from your end, please proceed accordingly.
                <br>For any queries or further assistance, please reach out to the concerned department.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA Technology Services Pvt. Ltd.<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body
