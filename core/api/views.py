from django.shortcuts import render
from django.db import models  # Add this line
from rest_framework import viewsets
from .models import Ticket
from .serializer import TicketSerializer
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Avg
from rest_framework.decorators import action
from django.utils import timezone
class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all().order_by('-created_at')
    serializer_class = TicketSerializer
    
    def create(self, request):
        serializer = TicketSerializer(data=request.data)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    
    def list(self, request):
        queryset = Ticket.objects.all().order_by('-created_at')
        
        category = request.query_params.get('category')
        if(category):
            queryset = queryset.filter(category=category)
            
        priority = request.query_params.get('priority')
        if(priority):
            queryset = queryset.filter(priority=priority)
            
        status_param = request.query_params.get('status')
        if(status_param):
            queryset = queryset.filter(status=status_param)
            
        search = request.query_params.get('search')
        if(search):
            queryset = queryset.filter(
                models.Q(title__icontains=search) | models.Q(description__icontains=search)
            )
            
        serializer = TicketSerializer(queryset, many=True)
        return Response(serializer.data)
    
    
    
    def partial_update(self, request, pk):
        try:
            ticket = Ticket.objects.get(pk=pk)
        except Ticket.DoesNotExist:
            return Response({'error': 'Ticket not found'}, status=404)
        
        serializer = TicketSerializer(ticket, data=request.data, partial=True)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        from datetime import timedelta, datetime
        
        total_tickets = Ticket.objects.count()
        open_tickets = Ticket.objects.filter(status='open').count()
        
        oldest_ticket = Ticket.objects.order_by('created_at').first()
        if oldest_ticket:
            days_since_first = (datetime.now() - oldest_ticket.created_at).days + 1
            avg_tickets_per_day = round(total_tickets / days_since_first, 1)
        else:
            avg_tickets_per_day = 0.0
            
        priority_breakdown = {}
        priority_counts = Ticket.objects.values('priority').annotate(count=Count('priority'))
        for item in priority_counts:
            priority_breakdown[item['priority']] = item['count']
        
        category_breakdown = {}
        category_counts = Ticket.objects.values('category').annotate(count=Count('category'))
        for item in category_counts:
            category_breakdown[item['category']] = item['count']
            
        return Response({
            'total_tickets': total_tickets,
            'open_tickets': open_tickets,
            'avg_tickets_per_day': avg_tickets_per_day,
            'priority_breakdown': priority_breakdown,
            'category_breakdown': category_breakdown
        })
        
        
        