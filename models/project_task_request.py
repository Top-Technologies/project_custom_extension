# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ProjectTaskRequest(models.Model):
    _name = 'project.task.request'
    _description = 'Task Requirement / Request'
    _order = 'id desc'

    name = fields.Char(string='Requirement / Request', required=True)
    task_id = fields.Many2one('project.task', string='Task', ondelete='cascade', required=True, index=True)
    project_id = fields.Many2one('project.project', related='task_id.project_id', string='Task Project', store=True, readonly=True)
    
    # As requested: "insted of assignee the technical team they will select a project"
    target_project_id = fields.Many2one('project.project', string='Project', help="Select the project to which this task/request is submitted.")
    
    start_date = fields.Date(string='Starting Date', default=fields.Date.context_today)
    date_deadline = fields.Date(string='Deadline')
    description = fields.Text(string='Description of Requirement')
    status = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='new', required=True)
