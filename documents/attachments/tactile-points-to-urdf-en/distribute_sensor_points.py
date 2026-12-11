#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
脚本：将传感器点正确分配到各个手指的link2
- T16传感器：食指、中指、无名指、小指（每个手指30个点，共120个点）
- T30传感器：拇指（120个点）
"""

import json
import xml.etree.ElementTree as ET
from xml.dom import minidom

def load_points(json_file):
    """加载JSON文件中的点"""
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def create_point_visual(point_num, x, y, z, sensor_type):
    """为单个点创建可视化元素"""
    # 将坐标从毫米转换为米（根据JSON中的坐标值范围判断，这些值看起来是毫米）
    x_m = x / 1000.0
    y_m = y / 1000.0
    z_m = z / 1000.0
    
    visual = ET.Element('visual')
    origin = ET.SubElement(visual, 'origin')
    origin.set('xyz', f'{x_m} {y_m} {z_m}')
    origin.set('rpy', '0 0 0')
    
    geometry = ET.SubElement(visual, 'geometry')
    sphere = ET.SubElement(geometry, 'sphere')
    sphere.set('radius', '0.001')  # 1mm半径的小球
    
    material = ET.SubElement(visual, 'material')
    material.set('name', f'sensor_point_{sensor_type}_{point_num}')
    color = ET.SubElement(material, 'color')
    if sensor_type == 'T16':
        color.set('rgba', '1.0 0.0 0.0 1.0')  # 红色
    else:  # T30
        color.set('rgba', '0.0 0.0 1.0 1.0')  # 蓝色
    
    return visual

def distribute_sensor_points(urdf_file, output_file):
    """将传感器点分配到各个手指的link2"""
    # 加载点数据
    t16_data = load_points('points.t16.transformed.xz5p35_yx_zy15p86.json')
    t30_data = load_points('points_t30_transformed.json')
    
    # 解析URDF
    tree = ET.parse(urdf_file)
    root = tree.getroot()
    
    # 定义手指和对应的link2
    finger_links = {
        'index': 'right_hand_index_rota_link2',    # 食指
        'middle': 'right_hand_mid_link2',          # 中指
        'ring': 'right_hand_ring_link2',           # 无名指
        'pinky': 'right_hand_pinky_link2',         # 小指
        'thumb': 'right_hand_thumb_rota_link2'    # 拇指
    }
    
    # 找到所有link2
    links = {}
    for link in root.findall('link'):
        link_name = link.get('name')
        if link_name in finger_links.values():
            links[link_name] = link
    
    # 删除所有旧的传感器点
    for link_name, link in links.items():
        visuals_to_remove = []
        for visual in link.findall('visual'):
            material = visual.find('material')
            if material is not None:
                material_name = material.get('name', '')
                if 'sensor_point_' in material_name:
                    visuals_to_remove.append(visual)
        
        for visual in visuals_to_remove:
            link.remove(visual)
        print(f"已删除 {link_name} 中的 {len(visuals_to_remove)} 个旧传感器点")
    
    # 分配T16传感器点（每个手指都使用全部120个点）
    t16_points = t16_data['measurement_points']
    finger_names = ['index', 'middle', 'ring', 'pinky']
    
    for finger_name in finger_names:
        link_name = finger_links[finger_name]
        link = links[link_name]
        
        # 每个手指都添加全部120个点
        for point in t16_points:
            visual = create_point_visual(
                point['point'],
                point['x'],
                point['y'],
                point['z'],
                'T16'
            )
            link.append(visual)
        
        print(f"已添加 {len(t16_points)} 个T16点到 {link_name} ({finger_name})")
    
    # 分配T30传感器点到拇指（120个点全部）
    thumb_link = links[finger_links['thumb']]
    for point in t30_data['measurement_points']:
        visual = create_point_visual(
            point['point'],
            point['x'],
            point['y'],
            point['z'],
            'T30'
        )
        thumb_link.append(visual)
    
    print(f"已添加 {len(t30_data['measurement_points'])} 个T30点到 {finger_links['thumb']} (thumb)")
    
    # 美化XML输出
    xml_str = ET.tostring(root, encoding='unicode')
    dom = minidom.parseString(xml_str)
    pretty_xml = dom.toprettyxml(indent='  ')
    
    # 保存文件
    with open(output_file, 'w', encoding='utf-8') as f:
        lines = pretty_xml.split('\n')
        if lines[0].startswith('<?xml'):
            f.write(lines[0] + '\n')
            for line in lines[1:]:
                if line.strip():
                    f.write(line + '\n')
        else:
            f.write(pretty_xml)
    
    print(f"\n已成功更新 {output_file}")

if __name__ == '__main__':
    distribute_sensor_points(
        'xhand_right.urdf',
        'xhand_right.urdf'
    )
    # 同时更新urdf目录中的文件
    distribute_sensor_points(
        'urdf/xhand_right.urdf',
        'urdf/xhand_right.urdf'
    )

