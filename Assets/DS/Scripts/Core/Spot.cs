using System;
using System.Collections.Generic;
using DS.Sim;
using UnityEngine;

namespace DS
{
    // In a file of its own: Unity only saves components whose class has the name of its file.
    // One position for one body: a chair, a bunk, a urinal, a patch of floor by the bar. World places them, Play hands them out.
    public class Spot : MonoBehaviour
    {
        public static readonly List<Spot> All = new List<Spot>();
        public string place;                   // id from Sim.Places
        public string pose = "stand";          // stand, sit, lie, lean, work, play, drive, stool, floor
        public string only = "";               // act ids this spot is for, space separated; empty: any
        public Transform look;                 // what someone here looks at
        [NonSerialized] public Person user;
        void OnEnable() => All.Add(this); void OnDisable() => All.Remove(this);
        void OnDrawGizmos() { Gizmos.color = user != null ? Color.red : Color.cyan; Gizmos.DrawWireSphere(transform.position + Vector3.up * .1f, .15f); Gizmos.DrawRay(transform.position + Vector3.up * .1f, transform.forward * .5f); }
    }
}
